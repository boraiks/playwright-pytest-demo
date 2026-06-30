import subprocess
import sys
import time
import urllib.request

import pytest

@pytest.fixture(scope="session", autouse=True)
def start_server():

    proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app.main:app", "--port", "8000"]
    )

    for _ in range(50):
        try:
            urllib.request.urlopen("http://127.0.0.1:8000/api/devices")
            break
        except Exception:
            time.sleep(0.2)

    yield

    proc.terminate()