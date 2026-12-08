from http.client import HTTPConnection
from pathlib import Path
import json
import os
import socket
import subprocess
import tempfile
import time

with socket.socket() as listener:
    listener.bind(("127.0.0.1", 0))
    port = listener.getsockname()[1]


def get(path):
    conn = HTTPConnection("127.0.0.1", port, timeout=2)
    try:
        conn.request("GET", path)
        response = conn.getresponse()
        return response.status, response.read()
    finally:
        conn.close()


with tempfile.TemporaryFile(mode="w+t", encoding="utf-8") as log:
    app = subprocess.Popen(
        ["node", "server.js"], cwd=Path(".next/standalone"), stdout=log,
        stderr=subprocess.STDOUT,
        env={**os.environ, "NODE_ENV": "production", "HOSTNAME": "127.0.0.1", "PORT": str(port)},
    )
    try:
        deadline = time.monotonic() + 40
        while time.monotonic() < deadline:
            if app.poll() is not None:
                raise RuntimeError(f"server exited {app.returncode}")
            try:
                status, health = get("/api/health")
                break
            except (OSError, TimeoutError):
                time.sleep(0.25)
        else:
            raise RuntimeError("standalone did not start")
        assert status == 200 and json.loads(health) == {"ok": True, "mode": "synthetic"}
        status, page = get("/")
        assert status == 200 and b"Test desk lamp" in page
        assert app.poll() is None
        print("HTTP /api/health 200 synthetic")
        print("HTTP / 200 Test desk lamp")
    except Exception:
        log.seek(0)
        print(log.read())
        raise
    finally:
        if app.poll() is None:
            app.terminate()
            try:
                app.wait(5)
            except subprocess.TimeoutExpired:
                app.kill()
                app.wait()
        print("CLEANUP server stopped")
