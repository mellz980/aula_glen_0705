import requests

url = "http://localhost:11434/api/generate"

while True:
    pergunta = input("Você: ")

    if pergunta.lower() in ["sair", "exit", "quit"]:
        break

    payload = {
        "model": "qwen2.5:0.5b",
        "prompt": pergunta,
        "stream": False
    }

    response = requests.post(url, json=payload)

    if response.status_code == 200:
        data = response.json()
        print("\nIA:", data["response"])
        print()
    else:
        print("Erro:", response.status_code, response.text)