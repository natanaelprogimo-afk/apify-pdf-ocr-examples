"""Turn a PDF link into RAG chunks. Usage: python pdf_to_chunks.py [pdf-url]"""
import json
import os
import sys
import urllib.request

API = "https://api.apify.com/v2/acts/cast_hillcrest~pdf-to-markdown-rag/run-sync-get-dataset-items"

url = sys.argv[1] if len(sys.argv) > 1 else "https://arxiv.org/pdf/1706.03762"
request = urllib.request.Request(
    API,
    data=json.dumps({"urls": [url]}).encode(),
    headers={"Content-Type": "application/json", "Authorization": f"Bearer {os.environ['APIFY_TOKEN']}"},
)
with urllib.request.urlopen(request, timeout=300) as response:
    items = json.load(response)

for item in items:
    if item["status"] != "ok":
        sys.exit(item["error"])
    print(f"{item['totalPages']} pages, {len(item['chunks'])} chunks")
    for chunk in item["chunks"][:3]:
        print(f"\n[pages {chunk['pageStart']}-{chunk['pageEnd']}] {chunk['heading']}")
        print(chunk["text"][:200])
