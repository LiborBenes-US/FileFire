from flask import Flask, request, render_template_string, send_from_directory, redirect, url_for
import os
import time

app = Flask(__name__)

# Setup directories on your Windows Desktop
BASE_DIR = os.path.join(os.path.expanduser("~"), "Desktop", "TransferredFiles")
UPLOAD_FOLDER = os.path.join(BASE_DIR, "Files")
TEXT_FOLDER = os.path.join(BASE_DIR, "Texts")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(TEXT_FOLDER, exist_ok=True)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>FileFire</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body { font-family: sans-serif; margin: 20px; max-width: 600px; background: #b2ffff; color: #333; }
        .card { background: white; padding: 15px; margin-bottom: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        h1 { color: red; }
        h3 { margin-top: 0; color: #0066cc; }
        textarea { width: 100%; box-sizing: border-box; padding: 10px; margin-bottom: 10px; border: 1px solid #ccc; border-radius: 4px; }
        input[type="file"] { margin-bottom: 15px; width: 100%; }
        input[type="submit"] { background: #0066cc; color: white; border: none; padding: 12px 20px; border-radius: 4px; cursor: pointer; font-size: 16px; width: 100%; margin-bottom: 10px; }
        .btn-danger { background: #cc0000 !important; margin-top: 20px; color: white; border: none; padding: 10px; border-radius: 4px; cursor: pointer; width: 100%; }
        ul { padding-left: 20px; }
        li { margin-bottom: 15px; word-break: break-all; font-size: 16px; }
        .text-container { margin-bottom: 15px; }
        .text-box { background: #eee; padding: 10px; border-radius: 4px; white-space: pre-wrap; font-size: 14px; margin-bottom: 5px; }
        .download-link { color: #0066cc; font-weight: bold; text-decoration: none; background: #e6f2ff; padding: 5px 10px; border-radius: 4px; display: inline-block; margin-top: 5px; font-size: 14px; }
    </style>
</head>
<body>

    <h1><center><b>FileFire</b></center></h>
    <h4><center>Local File & Text Share</center></h4>

    <button onclick="location.reload();" style="background: #28a745; color: white; border: none; padding: 12px; border-radius: 4px; cursor: pointer; width: 100%; margin-bottom: 15px; font-weight: bold; font-size: 16px;">🔄 Tap to Refresh / Check New Files</button>

    <!-- SECTION 1: UPLOAD FORM -->
    <div class="card">
        <h3>📤 Send Content</h3>
        <form method="POST" action="/" enctype="multipart/form-data">
            <textarea name="text_data" placeholder="Paste quick text or links here..." rows="3"></textarea>
            <!-- FIXED: Allowed .txt files inside the file browser button natively -->
            <input type="file" id="filePicker" name="file_data" accept=".txt,.png,.jpg,.jpeg,text/plain"><br>
            <input type="submit" value="Transfer File / Text">
        </form>
    </div>

    <!-- SECTION 2: TEXT SHARING (FOR PASTED TEXTS) -->
    <div class="card">
        <h3>🗒 Pasted Texts (Newest First)</h3>
        {% if texts %}
            {% for t_file, content in texts %}
                <div class="text-container">
                    <div class="text-box">{{ content }}</div>
                    <a href="/download-text/{{ t_file }}" class="download-link">📥 Save Text as .txt file</a>
                </div>
                <hr style="border: 0; border-top: 1px solid #ddd; margin: 10px 0;">
            {% endfor %}
        {% else %}
            <p style="color: #777;">No text shared yet.</p>
        {% endif %}
    </div>

    <!-- SECTION 3: FILE SHARING (FOR ALL IMAGES & ACTUAL TXT DOCUMENTS) -->
    <div class="card">
        <h3>📁 Shared Files & Documents</h3>
        {% if files %}
            <ul>
            {% for f in files %}
                <li>
                    <span>{{ f }}</span><br>
                    <a href="/files/{{ f }}" class="download-link" download>📥 Download File</a>
                </li>
            {% endfor %}
            </ul>
        {% else %}
            <p style="color: #777;">No files shared yet.</p>
        {% endif %}
    </div>

    <!-- SECTION 4: UTILITIES -->
    <form method="POST" action="/clear">
        <input type="submit" class="btn-danger" value="🗑 Clear All History" onclick="return confirm('Are you sure you want to delete everything?');">
    </form>

</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        text = request.form.get('text_data')
        file = request.files.get('file_data')
        
        # Save typed text
        if text and text.strip():
            filename = f"text_{int(time.time())}.txt"
            with open(os.path.join(TEXT_FOLDER, filename), "w", encoding="utf-8") as f:
                f.write(text.strip())
                
        # Save uploaded files (Handles images AND .txt documents safely)
        if file and file.filename:
            ext = os.path.splitext(file.filename)[1]
            if not ext:
                ext = '.jpg'
            # Creates a unique name like upload_171829.txt or upload_171829.jpg
            safe_filename = f"upload_{int(time.time())}{ext}"
            file.save(os.path.join(UPLOAD_FOLDER, safe_filename))
            
        return redirect(url_for('index'))

    files = sorted(os.listdir(UPLOAD_FOLDER), key=lambda x: os.path.getmtime(os.path.join(UPLOAD_FOLDER, x)), reverse=True)
    
    texts = []
    text_files = sorted(os.listdir(TEXT_FOLDER), key=lambda x: os.path.getmtime(os.path.join(TEXT_FOLDER, x)), reverse=True)
    for t_file in text_files:
        try:
            with open(os.path.join(TEXT_FOLDER, t_file), "r", encoding="utf-8") as f:
                texts.append((t_file, f.read()))
        except Exception:
            pass

    return render_template_string(HTML_TEMPLATE, files=files, texts=texts)

@app.route('/files/<path:filename>')
def download_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename, as_attachment=True)

@app.route('/download-text/<path:filename>')
def download_text(filename):
    return send_from_directory(TEXT_FOLDER, filename, as_attachment=True)

@app.route('/clear', methods=['POST'])
def clear_all():
    for folder in [UPLOAD_FOLDER, TEXT_FOLDER]:
        for filename in os.listdir(folder):
            try:
                os.remove(os.path.join(folder, filename))
            except Exception:
                pass
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
