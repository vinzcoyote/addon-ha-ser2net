"""Check the real init script and a binary round trip without a physical stick."""
import json
import os
import pty
import select
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path


def docker(*args):
    return subprocess.check_output(["docker", *args], text=True).strip()


image = sys.argv[1]
master, slave = pty.openpty()
options = json.loads(subprocess.check_output(
    ["yq", "-o=json", ".options", "ser2net/config.yaml"]))
options["serial_device"] = "/dev/ttyTEST"
with tempfile.TemporaryDirectory() as folder:
    # Use the image's Bashio and real service script. Mock only Supervisor data.
    Path(folder, "startup.sh").write_text("""
        declare -F bashio::app.port >/dev/null
        bashio::config() { jq -r --arg key "$1" '.[$key]' /data/options.json; }
        bashio::config.true() { test "$(bashio::config "$1")" = true; }
        bashio::apps() { [[ "$*" == *12346* ]] && echo 7001; }
        source /etc/cont-init.d/ser2net.sh
        grep -F 'serialdev,/dev/ttyTEST,115200N81,local,nobreak' /etc/ser2net/ser2net.yaml
        source /etc/services.d/ser2net/run
    """)
    for mode in ("tcp", "rfc2217"):
        options["network_mode"] = mode
        Path(folder, "options.json").write_text(json.dumps(options))
        cid = docker("run", "-d", "-v", os.ttyname(slave) + ":/dev/ttyTEST",
                     "-v", folder + ":/data", "-p", "127.0.0.1::12345",
                     "--entrypoint", "/bin/bash", image, "-ec", """
            test -x /init
            test -x /etc/services.d/ser2net/run
            test -x /etc/cont-init.d/ser2net.sh
            apk info -v gensio-libs yaml
            ldd /usr/sbin/ser2net
            exec bashio /data/startup.sh
        """)
        try:
            expected = "tcp,12345" if mode == "tcp" else "telnet(rfc2217),tcp,12345"
            for attempt in range(40):
                time.sleep(0.25)
                if docker("inspect", "-f", "{{.State.Running}}", cid) != "true":
                    raise RuntimeError("ser2net exited")
                if "115200N81,local,nobreak" in docker("logs", cid):
                    break
            cfg = docker("exec", cid, "cat", "/etc/ser2net/ser2net.yaml")
            assert "accepter: " + expected in cfg
            assert "max-connections: 1" in cfg
            assert "accepter: tcp,12346" in cfg
            for _ in range(30):
                logs = subprocess.check_output(["docker", "logs", cid],
                                               stderr=subprocess.STDOUT, text=True)
                if "Admin interface available on 7001/tcp" in logs:
                    break
                time.sleep(0.2)
            assert "ser2net version 4.6.11" in logs, logs
            assert "Admin interface available on 7001/tcp" in logs, logs
            assert "deprecated" not in logs, logs
            assert docker("inspect", "-f", "{{.State.Running}}", cid) == "true"
            if mode == "tcp":
                port = int(docker("port", cid, "12345/tcp").split(":")[-1])
                time.sleep(0.5)
                with socket.create_connection(("127.0.0.1", port), timeout=5) as conn:
                    msg = b"tcp-serial\x00\xff"
                    conn.sendall(msg)
                    data = b""
                    while len(data) < len(msg):
                        assert select.select([master], [], [], 5)[0], "serial timeout"
                        data += os.read(master, 1024)
                    assert data == msg
                    os.write(master, msg[::-1])
                    assert conn.recv(len(msg), socket.MSG_WAITALL) == msg[::-1]
                print("TCP binary round trip OK")
            print(mode, "configuration OK")
        finally:
            subprocess.run(["docker", "logs", "--tail", "15", cid])
            docker("rm", "-f", cid)
