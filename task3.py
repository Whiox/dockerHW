
import requests
import subprocess


for _ in range(14):
    requests.post("http://localhost:8000/increment")


response = requests.get("http://localhost:8000")
data = response.json()

count = int(data.get('count', '-1'))
if count == -1:
    raise Exception("No count field")


subprocess.run(["docker", "compose", "down"], check=True)
subprocess.run(["docker", "compose", "up", "-d", "--wait"], check=True)


response = requests.get("http://localhost:8000")

assert int(response.json().get('count', '-1')) == count


subprocess.run(["docker", "compose", "stop", "redis"], check=True)

assert requests.get("http://localhost:8000/healthz").status_code == 200
assert requests.get("http://localhost:8000/readyz").status_code == 503
assert requests.post("http://localhost:8000/increment").status_code == 503

subprocess.run(["docker", "compose", "start", "redis", "--wait"], check=True)


response = requests.get("http://localhost:8000")
assert int(response.json().get('count', '-1')) == count


for _ in range(6):
    requests.post("http://localhost:8000/increment")
    count += 1

response = requests.get("http://localhost:8000")
assert int(response.json().get('count', '-1')) == count

print("Done!")
