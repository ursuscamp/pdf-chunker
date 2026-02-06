import os
import uuid
from flask import Flask, render_template, request, send_file, flash, redirect, url_for
from pypdf import PdfWriter, PdfReader

app = Flask(__name__)
app.secret_key = os.urandom(24)
UPLOAD_FOLDER = '/tmp/pdf_chunker/uploads'
OUTPUT_FOLDER = '/tmp/pdf_chunker/output'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process_pdfs():
    if 'pdfs' not in request.files:
        flash('No files uploaded')
        return redirect(url_for('index'))

    files = request.files.getlist('pdfs')
    valid_pdfs = []
    for f in files:
        if f.filename.endswith('.pdf') and f.filename:
            valid_pdfs.append(f)

    if not valid_pdfs:
        flash('No valid PDF files uploaded')
        return redirect(url_for('index'))

    job_id = str(uuid.uuid4())
    output_path = os.path.join(OUTPUT_FOLDER, f'combined_{job_id}.pdf')
    merger = PdfWriter()

    for pdf in valid_pdfs:
        temp_path = os.path.join(UPLOAD_FOLDER, f'{job_id}_{pdf.filename}')
        pdf.save(temp_path)
        try:
            with open(temp_path, 'rb') as rf:
                reader = PdfReader(rf)
                page_count = len(reader.pages)
                if page_count > 1:
                    merger.append(rf, pages=(1, page_count))
        except Exception as e:
            flash(f'Error processing {pdf.filename}: {str(e)}')
            return redirect(url_for('index'))
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

    merger.write(output_path)
    merger.close()

    if not os.path.exists(output_path) or os.path.getsize(output_path) == 0:
        flash('Error: No pages to combine (all PDFs may have been single-page)')
        return redirect(url_for('index'))

    return send_file(output_path, as_attachment=True, download_name='combined.pdf')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
