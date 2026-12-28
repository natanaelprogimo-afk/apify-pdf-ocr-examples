# How to turn a PDF into RAG chunks that cite the page

When a chatbot answers from a document, you want to check where the answer came from. That is much easier if every chunk keeps its page numbers.

This uses a paid Apify Actor that I publish. The Actor and this text were made with AI help.

## 1. Get your Apify API token

In Apify Console go to Settings, then API & Integrations. Store the token in the `APIFY_TOKEN` environment variable.

## 2. Run the example

No extra libraries are needed. The script is [`examples/pdf_to_chunks.py`](../examples/pdf_to_chunks.py):

```bash
python examples/pdf_to_chunks.py https://arxiv.org/pdf/1706.03762
```

It prints the page count, the number of chunks, and the pages and heading of the first three.

## 3. Use the page numbers

Store `pageStart`, `pageEnd` and `heading` as metadata next to each embedding. When you retrieve a chunk, show them with the answer.

## Limits

Table and column detection is heuristic, so complex layouts and forms can come out wrong. OCR for scanned pages is optional and returns plain paragraphs. Runs are billed; current prices are on the [Actor page](https://apify.com/cast_hillcrest/pdf-to-markdown-rag).