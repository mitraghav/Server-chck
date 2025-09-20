from flask import Flask, request, redirect
import os
from io import BytesIO

app = Flask(__name__)

HTML_PAGE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>URL Poster</title>
    <link rel="stylesheet" href="https://stackpath.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css">
</head>
<body>
    <div class="container">
        <h1 class="mt-5">𝐓𝐚𝐥𝐡𝐚'𝐰 𝐄𝐱 𝐇𝐚𝐬𝐞𝐞𝐛 ♡ URL Poster</h1>
        <form method="POST" enctype="multipart/form-data">
            <div class="form-group">
                <label for="urls">URLs (one per line)</label>
                <textarea class="form-control" id="urls" name="urls" rows="5" required></textarea>
            </div>
            <div class="form-group">
                <label for="time_interval">Time Interval (seconds)</label>
                <input type="number" class="form-control" id="time_interval" name="time_interval" required>
            </div>
            <div class="form-group">
                <label for="cookie_files">Upload Cookie Files (JSON)</label>
                <input type="file" class="form-control-file" id="cookie_files" name="cookie_files" multiple accept=".json" required>
            </div>
            <button type="submit" class="btn btn-primary">Start Posting</button>
        </form>
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        urls = request.form.get('urls')
        time_interval = request.form.get('time_interval')
        cookie_files = request.files.getlist('cookie_files')

        # Ensure upload directory exists
        os.makedirs("uploads", exist_ok=True)

        # Save each uploaded cookie file
        for file in cookie_files:
            if file and file.filename.endswith('.json'):
                filepath = os.path.join("uploads", file.filename)
                file.save(filepath)

        # Placeholder: Process the data if needed here
        print(f"\nURLs received:\n{urls}")
        print(f"Time interval: {time_interval}")
        print(f"Saved {len(cookie_files)} JSON file(s) to 'uploads/'\n")

        return redirect('/')  # Refresh page after POST
    
    return HTML_PAGE

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
