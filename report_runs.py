import os
from dotenv import load_dotenv
from langsmith import Client

load_dotenv()

client = Client(
    api_url=os.getenv("LANGSMITH_ENDPOINT", "https://api.smith.langchain.com"),
    api_key=os.getenv("LANGSMITH_API_KEY"),
)

project_name = os.getenv("LANGSMITH_PROJECT", "caie-week2")
runs = list(client.list_runs(project_name=project_name, limit=20))

print(f"{'Name':<16} {'Status':<8} {'Latency(s)':<11} {'Tokens':<8} {'Cost($)':<10}")
print("-" * 60)

for r in runs:
    latency = (
        (r.end_time - r.start_time).total_seconds()
        if r.start_time and r.end_time
        else None
    )
    tokens = getattr(r, "total_tokens", None)
    cost = getattr(r, "total_cost", None)

    lat_str = f"{latency:.2f}" if latency is not None else "-"
    tok_str = str(tokens) if tokens is not None else "-"
    cost_str = f"{cost:.6f}" if cost is not None else "-"

    print(f"{(r.name or ''):<16} {(r.status or ''):<8} {lat_str:<11} {tok_str:<8} {cost_str:<10}")