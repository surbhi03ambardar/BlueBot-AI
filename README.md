# BlueBot AI

BlueBot AI is an AI-powered PDF Study Assistant built using Flask and Google Gemini AI.

Users can upload PDF documents and ask questions related to the uploaded content. The application extracts text from the PDF and uses Gemini AI to generate intelligent answers.

## Technologies Used

- Python
- Flask
- Google Gemini API
- PyPDF
- HTML
- CSS

## Features

- Upload PDF documents
- Extract text from PDFs
- Ask questions from uploaded content
- AI-powered answers using Gemini
- User-friendly interface

## Project Structure

BlueBot-AI
│
├── app.py
│
├── templates
│   └── index.html
│
├── static
│   └── style.css
│
└── uploads

## How to Run

1. Install dependencies

```bash
pip install flask
pip install pypdf
pip install google-generativeai
```

2. Add your Gemini API key in `app.py`

3. Run the application

```bash
python app.py
```

4. Open in browser

```text
http://127.0.0.1:5000
```

## Author

Surbhi Ambardar
