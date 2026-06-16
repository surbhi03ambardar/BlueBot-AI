from flask import Flask, render_template, request
from pypdf import PdfReader
import google.generativeai as genai
import os

app = Flask(__name__)

# Gemini API
genai.configure(
    api_key="API_KEY"
)

gemini = genai.GenerativeModel("gemini-2.5-flash")

# Upload Folder
UPLOAD_FOLDER = os.path.join(os.getcwd(), "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html", answer="")


# Extract PDF Text
def extract_text(pdf_path):
    try:
        reader = PdfReader(pdf_path)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    except Exception as e:
        print("PDF Error:", e)
        return ""


# Upload PDF
@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["pdf"]

    if file.filename == "":
        return render_template(
            "index.html",
            answer="No PDF selected."
        )

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    pdf_text = extract_text(filepath)

    print("\n========== PDF DEBUG ==========\n")
    print("TEXT LENGTH =", len(pdf_text))
    print("\nFIRST 2000 CHARACTERS:\n")
    print(pdf_text[:2000])
    print("\n===============================\n")

    if pdf_text.strip() == "":
        return render_template(
            "index.html",
            answer="Could not read PDF."
        )

    # Save extracted text
    with open("pdf_text.txt", "w", encoding="utf-8") as f:
        f.write(pdf_text)

    return render_template(
        "index.html",
        answer="✅ PDF uploaded successfully! Now ask your question below."
    )


# Ask Question
@app.route("/ask", methods=["POST"])
def ask():

    if not os.path.exists("pdf_text.txt"):
        return render_template(
            "index.html",
            answer="Please upload a PDF first."
        )

    with open("pdf_text.txt", "r", encoding="utf-8") as f:
        pdf_text = f.read()

    question = request.form["question"]

    prompt = f"""
You are BlueBot AI, an intelligent study assistant.

Answer ONLY from the PDF content provided below.

If the answer exists in the PDF,
give a detailed explanation.

If the answer is not found in the PDF,
reply exactly:

Answer not found in the uploaded PDF.

PDF Content:
{pdf_text[:15000]}

Question:
{question}

Detailed Answer:
"""

    try:

        response = gemini.generate_content(prompt)

        answer = response.text

    except Exception as e:

        answer = f"Gemini Error: {str(e)}"

    return render_template(
        "index.html",
        answer=answer
    )


if __name__ == "__main__":
    app.run(debug=False)