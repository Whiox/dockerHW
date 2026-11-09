
## Запуск

Создайте файл `.env` по схеме `.env.example`

```
docker build -t docker-hw .
docker run --rm -p 8000:8000 docker-hw
```

## Проверить содержимое

```
curl http://localhost:8000/
```
