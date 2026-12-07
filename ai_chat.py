import requests
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")
url="https://api.deepseek.com/chat/completions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json",
}

data={
    "model": "deepseek-chat",
    "messages": [
        {"role": "user", "content": "请帮我写一段Python代码，打印出一个人的姓名、年龄和爱好。"},
    ],
}
reponse = requests.post(url, headers=headers, json=data)

print("状态码：", reponse.status_code)

result=reponse.json()
print("返回结果：", result)
if reponse.status_code == 200:
    anser=result.get("choices")[0].get("message").get("content")
    print("AI回答：", anser)
