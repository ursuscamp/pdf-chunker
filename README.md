# PDF Chunker

Remove the first page from multiple PDFs and combine them into a single file.

I built this for my own special personal usecase.

## Quick Start

### With Docker Hub

```bash
docker pull yourusername/pdf-chunker
docker run -p 5000:5000 -v $(pwd)/output:/tmp/pdf_chunker/output yourusername/pdf-chunker
```

### With GHCR (GitHub Container Registry)

```bash
docker pull ghcr.io/yourusername/pdf-chunker
docker run -p 5000:5000 -v $(pwd)/output:/tmp/pdf_chunker/output ghcr.io/yourusername/pdf-chunker
```

### With Docker Compose

```yaml
services:
  pdf-chunker:
    image: yourusername/pdf-chunker
    ports:
      - "5000:5000"
    volumes:
      - ./output:/tmp/pdf_chunker/output
```

### Local Development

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
