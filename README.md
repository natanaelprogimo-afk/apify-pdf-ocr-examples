# PDF to RAG chunks and image OCR: API examples

Small, dependency-free examples for two paid Apify Actors that I publish (built with AI help):

- [PDF to Markdown for RAG](https://apify.com/cast_hillcrest/pdf-to-markdown-rag): Markdown plus chunks that keep page numbers and section headings.
- [Image to Text OCR](https://apify.com/cast_hillcrest/image-to-text-ocr): text, line positions and confidence from image URLs.

Tutorial: [PDF to RAG chunks that cite the page](docs/rag-chunks-with-page-citations.md).

## Run

Get your API token in Apify Console (Settings, then API & Integrations) and keep it out of your code:

```bash
export APIFY_TOKEN=...            # PowerShell: $env:APIFY_TOKEN="..."
python examples/pdf_to_chunks.py https://arxiv.org/pdf/1706.03762
node examples/ocr_images.mjs https://jeroen.github.io/images/testocr.png
```

## n8n

Import `n8n/pdf-to-rag-chunks.json`. In the HTTP Request node, create a "Header Auth" credential with name `Authorization` and value `Bearer YOUR_APIFY_TOKEN`. The workflow outputs one item per chunk, ready for an embeddings node.

## Each chunk

| Field | Meaning |
| --- | --- |
| `text` | Chunk content |
| `heading` | Section it belongs to |
| `pageStart`, `pageEnd` | Pages to cite |
| `index`, `chars` | Position and length |

## Limits

- Tables and column detection are heuristic, so complex layouts and forms can come out wrong.
- OCR for scanned PDFs is optional and returns plain paragraphs.
- Runs are billed by Apify. Current prices are on each Actor page.
