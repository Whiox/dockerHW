# Вы сами разрешили в чате делать на питоне) https://t.me/c/4428486906/465 -> https://t.me/c/4428486906/466

import os
import uuid
import subprocess
from pathlib import Path

import requests


project = f"dockerhw-test-{uuid.uuid4().hex[:8]}"
N = 14
TIMEOUT = 5
DOCKER_TIMEOUT = 500
PORT = 8001
counter = 0

def compose(*args: str):
    subprocess.run(
        ["docker", "compose", "-p", project, *args],
        check=True,
        timeout=DOCKER_TIMEOUT,
        env={**os.environ, "APP_PORT": str(PORT)}
    )


def req_get(path: str = ""):
    return requests.get(f"http://localhost:{PORT}/{path}", timeout=TIMEOUT)


def req_post(path: str = ""):
    return requests.post(f"http://localhost:{PORT}/{path}", timeout=TIMEOUT)


def stage_1():
    global counter
    compose("up", "-d", "--build", "--wait")
    response = req_get()
    if response.status_code != 200:
        raise Exception("Stage 1: failed to GET main page")
    if int(response.json().get('count', '-1')) != 0:
        raise Exception("Stage 1: non-zero counter")
    counter = 0


def stage_2():
    global counter
    for _ in range(N):
        response = req_post("increment")
        if response.status_code != 200:
            raise Exception("Stage 2: failed to POST increment")
        counter += 1

    response = req_get()
    if response.status_code != 200:
        raise Exception("Stage 2: failed to GET main page")
    if int(response.json().get('count', '-1')) != counter:
        raise Exception("Stage 2: wrong value on counter")


def stage_3():
    compose("up", "-d", "--no-deps", "--force-recreate", "--wait", "app")

    response = req_get()
    if response.status_code != 200:
        raise Exception("Stage 3: failed to GET main page")
    if int(response.json().get('count', '-1')) != counter:
        raise Exception("Stage 3: wrong value on counter")


def stage_4():
    global counter

    compose("stop", "redis")
    response = req_get("healthz")
    if response.status_code != 200:
        raise Exception("Stage 4: failed to GET healthz")
    
    response = req_get("readyz")
    if response.status_code != 503:
        raise Exception(f"Stage 4: GET readyz returned wrong status code: {response.status_code} instead of 503")
    
    response = req_post("increment")
    if response.status_code != 503:
        raise Exception(f"Stage 4: POST increment returned wrong status code: {response.status_code} instead of 503")

    compose("start", "redis", "--wait")

    response = req_get()
    if response.status_code != 200:
        raise Exception("Stage 4: failed to GET main page after redis recovery")
    if int(response.json().get('count', '-1')) != counter:
        raise Exception("Stage 4: counter changed after Redis recovery")

    response = req_post("increment")
    if response.status_code != 200:
        raise Exception("Stage 4: failed to POST increment")
    counter += 1

    response = req_get()
    if response.status_code != 200:
        raise Exception("Stage 4: failed to GET main page")
    if int(response.json().get('count', '-1')) != counter:
        raise Exception("Stage 4: wrong value on counter")


def stage_5():
    compose("stop", "app", "redis")

    backup_dir = Path("backups").resolve()
    backup_dir.mkdir(exist_ok=True)
    archive = f"{project}.tar.gz"

    subprocess.run(
        [
            "docker", "run", "--rm",
            "-v", f"{project}_redis-data:/data:ro",
            "-v", f"{backup_dir}:/backup",
            "redis:7.4-alpine",
            "tar", "czpf", f"/backup/{archive}", "-C", "/data", ".",
        ],
        check=True,
        timeout=DOCKER_TIMEOUT,
    )

    backup = backup_dir / archive
    if not backup.is_file() or backup.stat().st_size == 0:
        raise Exception("Stage 5: backup missing or empty")


def stage_6():
    compose("down", "-v")


try:
    for index, stage in enumerate([
        stage_1,
        stage_2,
        stage_3,
        stage_4,
        stage_5,
    ]):
        print(f"stage {index + 1}: begin")
        stage()
        print(f"stage {index + 1}: done!")


finally:
    stage_6()
