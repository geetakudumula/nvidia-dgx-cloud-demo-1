# Hello World on NVIDIA DGX Cloud with NIM API

This project demonstrates a **minimal example** of running inference using NVIDIA NIM APIs, which are accelerated on **DGX Cloud**.

---

## Architecture

![Architecture Diagram](diagram.png)

**Flow:**
1. **Client (MacBook)** stores the API key and runs a Python script / cURL.
2. Request is sent to **NVIDIA Build API** (`integrate.api.nvidia.com`).
3. API Gateway authenticates & routes to **NIM Inference Service**.
4. The service executes the chosen model (`meta/llama-3.1-8b-instruct`) on a DGX A100/H100 GPU pool.
5. Response is returned → e.g., `1 + 1 = 2`.

---

## How to Run

1. Export your NVIDIA API key:
   ```bash
   export NVIDIA_API_KEY="your_key_here"
Install dependencies:

pip install requests


Run the script:

python nim_hello.py

Example Output
Answer: 2
Latency (s): 0.465

Why This Matters

Proves end-to-end usage of NVIDIA NIM accelerated by DGX Cloud.

Shows deterministic inference (temperature=0).

Latency demonstrates real API call execution.


---

## 4. Push README to GitHub

```bash
git add README.md diagram.png
git commit -m "Add README and architecture diagram"
git push
