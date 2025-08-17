import os, time, requests

API_KEY = os.environ["NVIDIA_API_KEY"]
url = "https://integrate.api.nvidia.com/v1/chat/completions"
payload = {
    "model": "meta/llama-3.1-8b-instruct",
    "temperature": 0,
    "max_tokens": 8,
    "messages": [
        {"role": "system", "content": "You are a terse math helper."},
        {"role": "user", "content": "What is 1 + 1?"}
    ]
}
t0 = time.time()
r = requests.post(url, headers={"Authorization": f"Bearer {API_KEY}",
                                "Content-Type": "application/json"},
                  json=payload, timeout=60)
r.raise_for_status()
ans = r.json()["choices"][0]["message"]["content"]
print("Answer:", ans)
print("Latency (s):", round(time.time()-t0, 3))

