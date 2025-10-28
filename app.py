from flask import Flask, request, jsonify
from email_summarizer import summarize_email
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/summarize', methods=['POST'])
def summarize():
    data = request.get_json()
    email_content = data.get('email_content', '')
    if not email_content:
        return jsonify({'error': 'No email content provided'}), 400
    
    summary = summarize_email(email_content)
    return jsonify(summary)

if __name__ == '__main__':
    app.run(debug=True)
