import requests

def get_response(prompt):
    data = {"model": "llama3.2", "prompt": prompt, "stream": False}
    return requests.post("http://localhost:11434/api/generate", json=data).json()["response"]

while True:
    prompt = input(">>> ")
    if prompt.lower() == "exit":
        break
    print(get_response(prompt))
