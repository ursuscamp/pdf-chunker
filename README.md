# PDF Chunker

Remove the first page from multiple PDFs and combine them into a single file.

I built this for my own special personal usecase.

## Quick Start

### With Docker

```bash
# Build
docker build -t pdf-chunker .

# Run
docker run -p 5000:5000 -v $(pwd)/output:/tmp/pdf_chunker/output pdf-chunker
```

Then open http://localhost:5000 in your browser.

### Without Docker

```bash
pip install -r requirements.txt
python app.py
```

## Usage

1. Drag and drop PDF files onto the upload area (or click to browse)
2. Click "Combine PDFs"
3. Download the merged PDF without first pages

## Notes

- All PDFs are processed locally on your server
- Single-page PDFs are automatically excluded
- Uploaded files are temporary and deleted after processing
