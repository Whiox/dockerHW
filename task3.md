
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


## Автоматическое тестирование
```
docker compose up  # перед запуском тестирования сервис должен быть поднят
python task3.py
```

Т.к. я писал на питоне (вы в чате написали, что можно на нём, а не на баше), то все команды запуска и проверки статус кодов написаны в скрипте task.py
Ну вот пример идеального запуска теста
```bash
(.venv) [whiox@MiWiFi-RD05-srv dockerHW]$ python task3.py
[+] down 3/3
 ✔ Container dockerhw-app-1   Removed                                                                                                                                       10.2s
 ✔ Container dockerhw-redis-1 Removed                                                                                                                                        0.2s
 ✔ Network dockerhw_default   Removed                                                                                                                                        0.1s
[+] up 3/3
 ✔ Network dockerhw_default   Created                                                                                                                                        0.0s
 ✔ Container dockerhw-redis-1 Healthy                                                                                                                                        6.5s
 ✔ Container dockerhw-app-1   Healthy                                                                                                                                       11.4s
[+] stop 1/1
 ✔ Container dockerhw-redis-1 Stopped                                                                                                                                        0.3s
[+] start 1/1
 ✔ Container dockerhw-redis-1 Healthy                                                                                                                                        5.7s
Done!
```
