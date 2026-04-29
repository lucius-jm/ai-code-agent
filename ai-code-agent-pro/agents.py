from openai import OpenAI
from config import OPENAI_API_KEY, MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

def call_llm(system, user):
    res = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user}
        ],
        temperature=0.2
    )
    return res.choices[0].message.content.strip()

def analyze(code):
    return call_llm("你是代码分析专家", f"分析以下代码问题:\n{code}")

def refactor(code):
    return call_llm("你是重构专家，只输出代码", f"优化代码:\n{code}")

def review(code):
    return call_llm("你是代码review专家", f"检查代码质量:\n{code}")
