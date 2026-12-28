// Read text from image links. Usage: node ocr_images.mjs [image-url ...]
const API = 'https://api.apify.com/v2/acts/cast_hillcrest~image-to-text-ocr/run-sync-get-dataset-items';
const urls = process.argv.length > 2 ? process.argv.slice(2) : ['https://jeroen.github.io/images/testocr.png'];
if (!process.env.APIFY_TOKEN) throw new Error('Set APIFY_TOKEN first');

const response = await fetch(API, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${process.env.APIFY_TOKEN}` },
  body: JSON.stringify({ urls }),
});
if (!response.ok) throw new Error(`Apify returned ${response.status}: ${await response.text()}`);

for (const item of await response.json()) {
  console.log(`\n${item.url}`);
  console.log(item.status === 'ok' ? item.text : `Error: ${item.error}`);
}
