import requests
import json

# ใส่ API Key ของ Typhoon ที่นี่
TYPHOON_API_KEY = "sk-FDHaOljpFxI06wQieN1qe4egRNtCfZk2A1pyyKwWVbiCWysE" # <--- ใส่ Key พี่ที่นี่
TYPHOON_API_URL = "https://api.opentyphoon.ai/v1/chat/completions"

def call_typhoon(prompt):
    headers = {
        "Authorization": f"Bearer {TYPHOON_API_KEY}",
        "Content-Type": "application/json"
    }
    
    data = {
        "model": "typhoon-v2.5-30b-a3b-instruct",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.4,
        "max_tokens": 1024,
        "top_p": 0.9
    }

    try:
        response = requests.post(TYPHOON_API_URL, headers=headers, json=data)
        print(response.status_code)
        print(response.text)
        response.raise_for_status()
        
        result = response.json()
        print(f"Typhoon Response: {result}")
        
        content_str = result['choices'][0]['message']['content']
        content_str = content_str.replace("```json", "").replace("```", "").strip()
        return json.loads(content_str)
        

    except Exception as e:
        print(f"Error calling Typhoon: {e}")
        return {"intent": "SEARCH", "confidence": 0.0, "text": ""}
