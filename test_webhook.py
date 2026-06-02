import os
import requests
from dotenv import load_dotenv

load_dotenv()


user_message = "Can you tell me about black holes in 3-4 lines"

request_message = {"message": user_message}

url = os.environ.get("N8N_TEST_WEBHOOK_URL")

response = requests.post(url, json=request_message)

print(response.status_code)

print(response.json()[0]["output"])