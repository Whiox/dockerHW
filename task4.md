
## Запуск
Создайте файл `.env` по схеме `.env.example`

```
docker compose up -d --build
curl -X POST http://localhost:8000/increment
curl http://localhost:8000/
```

## Сохранение при перезапуска

```
docker compose down
docker compose up -d
```

## Скрипт автопроверки всего
### Установите библитеку requests для тестирования
```
pip install -r requirements_test.txt
```
### Запуск
```
python scripts/check.py
```
### Вы писали, что можно на питоне, но в README всё ещё написано, что у проверяющего только docker и curl
```
https://t.me/c/4428486906/465 -> https://t.me/c/4428486906/466
```

## Два успешных запуска подряд
```
(.venv) [whiox@MiWiFi-RD05-srv dockerHW]$ python scripts/check.py 
stage 1: begin
[+] Building 4.0s (13/13) FINISHED                                                                                                                                               
 => [internal] load local bake definitions                                                                                                                                  0.0s
 => => reading from stdin 532B                                                                                                                                              0.0s
 => [internal] load build definition from Dockerfile                                                                                                                        0.0s
 => => transferring dockerfile: 263B                                                                                                                                        0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                                                                                         2.7s
 => [internal] load .dockerignore                                                                                                                                           0.0s
 => => transferring context: 57B                                                                                                                                            0.0s
 => [1/6] FROM docker.io/library/python:3.12-slim@sha256:5e2bdb1b0d542d5039cffb8181c65930093949194a65c365dfb1b0fe13a4fa5b                                                   0.0s
 => => resolve docker.io/library/python:3.12-slim@sha256:5e2bdb1b0d542d5039cffb8181c65930093949194a65c365dfb1b0fe13a4fa5b                                                   0.0s
 => [internal] load build context                                                                                                                                           0.0s
 => => transferring context: 150B                                                                                                                                           0.0s
 => CACHED [2/6] WORKDIR /app                                                                                                                                               0.0s
 => CACHED [3/6] COPY app/requirements.txt .                                                                                                                                0.0s
 => CACHED [4/6] RUN ["pip", "install", "-r", "requirements.txt"]                                                                                                           0.0s
 => CACHED [5/6] COPY app/ .                                                                                                                                                0.0s
 => [6/6] RUN useradd --uid 418 --create-home appuser                                                                                                                       0.4s
 => exporting to image                                                                                                                                                      0.4s
 => => exporting layers                                                                                                                                                     0.2s
 => => exporting manifest sha256:1426c4ae4ea0ef492054678d9f2d5e74f91bfb783b6b740e15e9a59d7140f098                                                                           0.0s
 => => exporting config sha256:72acbd84fc1220dc7318c01171771cce2fbf993878f4ced35152bef647a9a70c                                                                             0.0s
 => => exporting attestation manifest sha256:33c847c7f063dd2c408fa7c9ffd56633e8e073cc2f04d20d4caf34bb29e46496                                                               0.0s
 => => exporting manifest list sha256:28e10d05d35d7f688d6db34574b9098225573f94c9674ff806215f8599dbccc1                                                                      0.0s
 => => naming to docker.io/library/dockerhw-test-5cb9ad78-app:latest                                                                                                        0.0s
 => => unpacking to docker.io/library/dockerhw-test-5cb9ad78-app:latest                                                                                                     0.0s
 => resolving provenance for metadata file                                                                                                                                  0.0s
[+] up 5/5
 ✔ Image dockerhw-test-5cb9ad78-app         Built                                                                                                                            4.1s
 ✔ Network dockerhw-test-5cb9ad78_default   Created                                                                                                                          0.1s
 ✔ Volume dockerhw-test-5cb9ad78_redis-data Created                                                                                                                          0.0s
 ✔ Container dockerhw-test-5cb9ad78-redis-1 Healthy                                                                                                                          6.6s
 ✔ Container dockerhw-test-5cb9ad78-app-1   Healthy                                                                                                                         11.5s
stage 1: done!
stage 2: begin
stage 2: done!
stage 3: begin
[+] up 1/1
 ✔ Container dockerhw-test-5cb9ad78-app-1 Healthy                                                                                                                           16.1s
stage 3: done!
stage 4: begin
[+] stop 1/1
 ✔ Container dockerhw-test-5cb9ad78-redis-1 Stopped                                                                                                                          0.4s
[+] start 1/1
 ✔ Container dockerhw-test-5cb9ad78-redis-1 Healthy                                                                                                                          5.8s
stage 4: done!
stage 5: begin
[+] stop 2/2
 ✔ Container dockerhw-test-5cb9ad78-app-1   Stopped                                                                                                                         10.2s
 ✔ Container dockerhw-test-5cb9ad78-redis-1 Stopped                                                                                                                          0.3s
stage 5: done!
stage 6: begin
[+] down 4/4
 ✔ Container dockerhw-test-5cb9ad78-app-1   Removed                                                                                                                          0.0s
 ✔ Container dockerhw-test-5cb9ad78-redis-1 Removed                                                                                                                          0.0s
 ✔ Volume dockerhw-test-5cb9ad78_redis-data Removed                                                                                                                          0.0s
 ✔ Network dockerhw-test-5cb9ad78_default   Removed                                                                                                                          0.1s
stage 6: done!
```
```
(.venv) [whiox@MiWiFi-RD05-srv dockerHW]$ python scripts/check.py 
stage 1: begin
[+] Building 2.0s (13/13) FINISHED                                                                                                                                               
 => [internal] load local bake definitions                                                                                                                                  0.0s
 => => reading from stdin 532B                                                                                                                                              0.0s
 => [internal] load build definition from Dockerfile                                                                                                                        0.0s
 => => transferring dockerfile: 263B                                                                                                                                        0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                                                                                         1.5s
 => [internal] load .dockerignore                                                                                                                                           0.0s
 => => transferring context: 57B                                                                                                                                            0.0s
 => [1/6] FROM docker.io/library/python:3.12-slim@sha256:5e2bdb1b0d542d5039cffb8181c65930093949194a65c365dfb1b0fe13a4fa5b                                                   0.0s
 => => resolve docker.io/library/python:3.12-slim@sha256:5e2bdb1b0d542d5039cffb8181c65930093949194a65c365dfb1b0fe13a4fa5b                                                   0.0s
 => [internal] load build context                                                                                                                                           0.0s
 => => transferring context: 127B                                                                                                                                           0.0s
 => CACHED [2/6] WORKDIR /app                                                                                                                                               0.0s
 => CACHED [3/6] COPY app/requirements.txt .                                                                                                                                0.0s
 => CACHED [4/6] RUN ["pip", "install", "-r", "requirements.txt"]                                                                                                           0.0s
 => CACHED [5/6] COPY app/ .                                                                                                                                                0.0s
 => CACHED [6/6] RUN useradd --uid 418 --create-home appuser                                                                                                                0.0s
 => exporting to image                                                                                                                                                      0.2s
 => => exporting layers                                                                                                                                                     0.0s
 => => exporting manifest sha256:4f11ecea84f1dde5cbd94180d31bc526528aa9158b646d6756f266792eaef607                                                                           0.0s
 => => exporting config sha256:a2fb0dad292797ad700436ef2e7dc5984739625f0318e307f91433f34ad91848                                                                             0.0s
 => => exporting attestation manifest sha256:4ef491f38ce6a0090e58bea8c5f6026c2f5eacdf5778dc4d553459ac7e551886                                                               0.0s
 => => exporting manifest list sha256:b54448beb8232b9a7c50ca9fba87df10f4753a387f81e8405fec98e592812598                                                                      0.0s
 => => naming to docker.io/library/dockerhw-test-643fff36-app:latest                                                                                                        0.0s
 => => unpacking to docker.io/library/dockerhw-test-643fff36-app:latest                                                                                                     0.0s
 => resolving provenance for metadata file                                                                                                                                  0.0s
[+] up 5/5
 ✔ Image dockerhw-test-643fff36-app         Built                                                                                                                            2.1s
 ✔ Network dockerhw-test-643fff36_default   Created                                                                                                                          0.1s
 ✔ Volume dockerhw-test-643fff36_redis-data Created                                                                                                                          0.0s
 ✔ Container dockerhw-test-643fff36-redis-1 Healthy                                                                                                                          6.6s
 ✔ Container dockerhw-test-643fff36-app-1   Healthy                                                                                                                         11.5s
stage 1: done!
stage 2: begin
stage 2: done!
stage 3: begin
[+] up 1/1
 ✔ Container dockerhw-test-643fff36-app-1 Healthy                                                                                                                           16.1s
stage 3: done!
stage 4: begin
[+] stop 1/1
 ✔ Container dockerhw-test-643fff36-redis-1 Stopped                                                                                                                          0.3s
[+] start 1/1
 ✔ Container dockerhw-test-643fff36-redis-1 Healthy                                                                                                                          5.7s
stage 4: done!
stage 5: begin
[+] stop 2/2
 ✔ Container dockerhw-test-643fff36-redis-1 Stopped                                                                                                                          0.2s
 ✔ Container dockerhw-test-643fff36-app-1   Stopped                                                                                                                         10.2s
stage 5: done!
[+] down 4/4
 ✔ Container dockerhw-test-643fff36-redis-1 Removed                                                                                                                          0.0s
 ✔ Container dockerhw-test-643fff36-app-1   Removed                                                                                                                          0.0s
 ✔ Volume dockerhw-test-643fff36_redis-data Removed                                                                                                                          0.0s
 ✔ Network dockerhw-test-643fff36_default   Removed                                                                                                                          0.1s
(.venv) [whiox@MiWiFi-RD05-srv dockerHW]$ python scripts/check.py 
stage 1: begin
[+] Building 3.0s (13/13) FINISHED                                                                                                                                               
 => [internal] load local bake definitions                                                                                                                                  0.0s
 => => reading from stdin 532B                                                                                                                                              0.0s
 => [internal] load build definition from Dockerfile                                                                                                                        0.0s
 => => transferring dockerfile: 263B                                                                                                                                        0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                                                                                         2.5s
 => [internal] load .dockerignore                                                                                                                                           0.0s
 => => transferring context: 57B                                                                                                                                            0.0s
 => [1/6] FROM docker.io/library/python:3.12-slim@sha256:5e2bdb1b0d542d5039cffb8181c65930093949194a65c365dfb1b0fe13a4fa5b                                                   0.0s
 => => resolve docker.io/library/python:3.12-slim@sha256:5e2bdb1b0d542d5039cffb8181c65930093949194a65c365dfb1b0fe13a4fa5b                                                   0.0s
 => [internal] load build context                                                                                                                                           0.0s
 => => transferring context: 127B                                                                                                                                           0.0s
 => CACHED [2/6] WORKDIR /app                                                                                                                                               0.0s
 => CACHED [3/6] COPY app/requirements.txt .                                                                                                                                0.0s
 => CACHED [4/6] RUN ["pip", "install", "-r", "requirements.txt"]                                                                                                           0.0s
 => CACHED [5/6] COPY app/ .                                                                                                                                                0.0s
 => CACHED [6/6] RUN useradd --uid 418 --create-home appuser                                                                                                                0.0s
 => exporting to image                                                                                                                                                      0.2s
 => => exporting layers                                                                                                                                                     0.0s
 => => exporting manifest sha256:c26f22f09c3b81888930b780c0e624657ee9cc6d91933a92c0df07d050289662                                                                           0.0s
 => => exporting config sha256:5b69891bda3420b0e78d95ae8aab9382d34ba5eed210706eb77115982b290b89                                                                             0.0s
 => => exporting attestation manifest sha256:720d0c88be416439da6a012caaca3bd8e204daf4fc7ab2b9a92ea2121cf8a4fa                                                               0.0s
 => => exporting manifest list sha256:1a0f5a3a7f7a99453bab55473552cf8f1b6f46158516974ce136fefc7a24e0fe                                                                      0.0s
 => => naming to docker.io/library/dockerhw-test-e7db0033-app:latest                                                                                                        0.0s
 => => unpacking to docker.io/library/dockerhw-test-e7db0033-app:latest                                                                                                     0.0s
 => resolving provenance for metadata file                                                                                                                                  0.0s
[+] up 5/5
 ✔ Image dockerhw-test-e7db0033-app         Built                                                                                                                            3.1s
 ✔ Network dockerhw-test-e7db0033_default   Created                                                                                                                          0.0s
 ✔ Volume dockerhw-test-e7db0033_redis-data Created                                                                                                                          0.0s
 ✔ Container dockerhw-test-e7db0033-redis-1 Healthy                                                                                                                          6.6s
 ✔ Container dockerhw-test-e7db0033-app-1   Healthy                                                                                                                         11.5s
stage 1: done!
stage 2: begin
stage 2: done!
stage 3: begin
[+] up 1/1
 ✔ Container dockerhw-test-e7db0033-app-1 Healthy                                                                                                                           16.1s
stage 3: done!
stage 4: begin
[+] stop 1/1
 ✔ Container dockerhw-test-e7db0033-redis-1 Stopped                                                                                                                          0.2s
[+] start 1/1
 ✔ Container dockerhw-test-e7db0033-redis-1 Healthy                                                                                                                          5.7s
stage 4: done!
stage 5: begin
[+] stop 2/2
 ✔ Container dockerhw-test-e7db0033-app-1   Stopped                                                                                                                         10.3s
 ✔ Container dockerhw-test-e7db0033-redis-1 Stopped                                                                                                                          0.2s
stage 5: done!
[+] down 4/4
 ✔ Container dockerhw-test-e7db0033-redis-1 Removed                                                                                                                          0.1s
 ✔ Container dockerhw-test-e7db0033-app-1   Removed                                                                                                                          0.1s
 ✔ Volume dockerhw-test-e7db0033_redis-data Removed                                                                                                                          0.0s
 ✔ Network dockerhw-test-e7db0033_default   Removed 
```