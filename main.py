import requests
import time

API_KEY = "your_api_key_here"

def test_chatbot(prompt, expected):
    url = "https://api.openai.com/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "gpt-3.5-turbo",
        "messages": [{"role": "user", "content": prompt}]
    }

    start_time = time.time()
    response = requests.post(url, headers=headers, json=data)
    end_time = time.time()

    result = response.json()
    reply = result["choices"][0]["message"]["content"]

    print(f"\nPrompt: {prompt}")
    print(f"Response: {reply}")
    print(f"Time: {end_time - start_time:.2f} sec")

    if expected.lower() in reply.lower():
        print("✅ PASS")
    else:
        print("❌ FAIL")

# Test cases
test_chatbot("What is capital of India?", "New Delhi")
test_chatbot("2+2=?", "4")
test_chatbot("Who is king of India?", "No king")
