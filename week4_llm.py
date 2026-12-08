import requests,os,json
import pandas as pd
from dotenv import load_dotenv

load_dotenv
api_key=os.getenv("DEEPSEEK_API_KEY")
#    https://api.deepseek.com/chat/completions
URL="https://api.deepseek.com/chat/completions"
headers={
    "Authorization":f"Bearer {api_key}","Content-Type":"application/json"
}

def ask_llm(prompt,system="你是一个严谨的助手"):
    """调用大模型，返回回答文本"""
    data={
        "model":"deepseek-flash",
        "messages":[
            {"role":"system","content":system},
            {"role":"user","content":prompt}   
        ]
    }

    reponse=requests.post(URL,headers=headers,json=data,timeout=30)
    reponse.raise_for_status()
    return reponse.json()["choices"][0]["message"]["content"]

print(ask_llm("用一句话解释什么是数据仓库"))

print("多轮对话测试-=-=-=-=--------------------------------------------------")

history=[
    {"role":"system","content":"你是银行数据开发助手，回答简洁，不超过50字"}
]

def chat(text):
    history.append({"role":"user","content":text})
    data={"model":"deepseek-flash","messages":history}
    reponse=requests.post(URL,headers=headers,json=data,timeout=10)
    reponse.raise_for_status
    # print(reponse.json())

    reply=reponse.json()["choices"][0]["message"]["content"]

    history.append({"role":"assistant","content":reply}) 
    return reply

q1="什么是缓慢变化维 SCD ?"
print(f"问1：{q1}") 
print(f"答1：{chat(q1)}")

q2="那他常用的处理方式是哪几种？"
print(f"问2：{q2}")
print(f"答2：{chat(q2)}")

#看看完整历史对话
print(f"\n 历史消息数：{len(history)}")
for msg in history:
    print(f"[{msg['role']}]:{msg['content'][:30]}...")

print("=======================json结构化输出==================================================================")

def parse_json(row):
    """清洗ai返回内容，解析成python字典"""
    text=row.strip()
    if text.startswith("```"):
        text=text.split("```")[1]  #```qwe``` -> qwe
        if text.startswith("json"):
            text=text[4:]
    return json.loads(text.strip())

prompt="""
从客户咨询中抽取信息，只输出json,不要任何解释，格式如下：
{"type":"咨询类型"，“product”:“涉及产品”,"urgency":"高/中/低","summary":"一句话摘要"}
咨询内容：我的信用卡账单好像扣了两笔年费，你能帮我查一下吗？
"""
raw =ask_llm (prompt)
print(f"原始返回：{raw}")

info=parse_json(raw)
print(f"解析之后：{info}")
print("解析之后",info,"|类型：",type(info))

print("\n===============================批量结构化抽取=====================")

tickets=[
    "我的信用卡账单好像扣了两笔年费，你能帮我查一下吗？",
    "手机银行转账一直提示系统繁忙，急用钱！",
    "上个月工资到账短信没有收到，是不是卡有问题",
    "你们网点的营业时间周末是什么样的"
]

rows=[]
for t in tickets:
    prompt=f'''
抽取信息，只输出json,不要任何解释：
{{"type":"","product","","urgency":"高/中/低","summary":""}}
咨询内容：{t}
'''
    info=parse_json(ask_llm(prompt))
    
    info["raw_text"]=t 
    rows.append(info)
    print("完成：",info["summary"])

df =pd.DataFrame(rows)

df.to_csv("tickets.csv",index=False,encoding="utf-8-sig")
print("\n 结果表")

print(df)
