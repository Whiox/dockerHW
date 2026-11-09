
## Запуск

Создайте файл `.env` по схеме `.env.example`

```
docker compose up -d --build
curl -X POST http://localhost:8000/increment
```

## Сохранение при перезапуска

```
docker compose down
docker compose up -d
```


## Проверить содержимое

```
curl http://localhost:8000/
```
