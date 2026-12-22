from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

prompts = [
    "In one sentence, explain what a Python virtual environment does.",
    "Give 3 bullet points comparing prompt engineering and context engineering.",
    "Draft a short checklist for debugging a LangChain run that has high latency and high token usage.",
]

for i, prompt in enumerate(prompts, start=1):
    response = llm.invoke(prompt)
    print(f"--- Run {i} ---")
    print(response.content)
    print()