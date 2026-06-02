import requests

while True:
    prompt = input("\n>>> ")
    if prompt.lower() == "exit": 
        break
    
    
    res = requests.post("http://localhost:11434/api/generate", 
                        json={"model": "llama3.2", "prompt": prompt, "stream": True}, 
                        stream=True)
    
    
    for line in res.iter_lines():
        if line:
            print(line.decode().split('"response":"')[1].split('"')[0], end="", flush=True)
