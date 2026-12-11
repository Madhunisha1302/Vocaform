import streamlit as st
import speech_recognition as sr
from deep_translator import GoogleTranslator
import pdfplumber
import re
from io import BytesIO
from reportlab.pdfgen import canvas
from PyPDF2 import PdfReader, PdfWriter

recognizer = sr.Recognizer()

# ---------------------------
# Tamil voice input
# ---------------------------
def get_voice_input(prompt):
    with sr.Microphone() as source:
        st.info(f"🎤 {prompt}")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(source, timeout=6, phrase_time_limit=5)
            text = recognizer.recognize_google(audio, language="ta-IN")
            return text
        except:
            return ""

# ---------------------------
# Translate Tamil to English
# ---------------------------
def translate_text(text):
    try:
        return GoogleTranslator(source="auto", target="en").translate(text)
    except:
        return text

# ---------------------------
# Tamil prompts for this form
# ---------------------------
def get_tamil_prompt(field_label):
    prompts = {
        "Applicant Name": "உங்கள் பெயரை சொல்லுங்கள்",
        "Father / Mother Name": "உங்கள் அப்பா அல்லது அம்மா பெயரை சொல்லுங்கள்",
        "Mobile Number": "உங்கள் மொபைல் எண்ணை சொல்லுங்கள்",
        "Occupation": "உங்கள் தொழிலை சொல்லுங்கள்",
        "Annual Family Income": "உங்கள் குடும்ப வருட வருமானத்தை சொல்லுங்கள்",
        "Address": "உங்கள் முகவரியை சொல்லுங்கள்",
        "District": "உங்கள் மாவட்டத்தை சொல்லுங்கள்",
        "PIN Code": "உங்கள் அஞ்சல் குறியீட்டை சொல்லுங்கள்"
    }

    return prompts.get(field_label, f"{field_label} சொல்லுங்கள்")

# ---------------------------
# Detect fields from PDF
# ---------------------------
def detect_fields(pdf_file):
    fields = {}

    with pdfplumber.open(pdf_file) as pdf:
        page = pdf.pages[0]
        words = page.extract_words()

        lines = {}

        for word in words:
            y = round(word["top"], 0)

            if y not in lines:
                lines[y] = []

            lines[y].append(word)

        for y, line_words in lines.items():
            line_words = sorted(line_words, key=lambda x: x["x0"])
            line_text = " ".join(w["text"] for w in line_words)

            if re.search(r"[.]{3,}|[_]{3,}", line_text):
                label = re.split(r"[.]{3,}|[_]{3,}", line_text)[0].strip()

                if len(label) > 2:
                    key = (
                        label.lower()
                        .replace(" ", "_")
                        .replace("/", "_")
                        .replace("'", "")
                    )

                    fields[key] = {
                        "label": label,
                        "x": max(w["x1"] for w in line_words) - 140,
                        "y": page.height - y - 5
                    }

    return fields

# ---------------------------
# Create filled PDF
# ---------------------------
def create_pdf(template_pdf, data, fields):
    packet = BytesIO()
    c = canvas.Canvas(packet)

    c.setFont("Helvetica", 11)

    for key, value in data.items():
        if key in fields:
            c.drawString(
                fields[key]["x"],
                fields[key]["y"],
                str(value)
            )

    c.save()
    packet.seek(0)

    overlay = PdfReader(packet)
    template = PdfReader(template_pdf)
    output = PdfWriter()

    for i in range(len(template.pages)):
        page = template.pages[i]

        if i == 0:
            page.merge_page(overlay.pages[0])

        output.add_page(page)

    with open("filled_form.pdf", "wb") as f:
        output.write(f)

# ---------------------------
# Streamlit UI
# ---------------------------
st.title("🎤 VocaForm : AI Based Form Filling Assistant")

uploaded_pdf = st.file_uploader("PDF Form Upload செய்யவும்", type=["pdf"])

if uploaded_pdf:

    if "form_data" not in st.session_state:
        st.session_state.form_data = {}

    uploaded_pdf.seek(0)
    fields = detect_fields(uploaded_pdf)

    st.subheader("Detected Fields")
    st.write([fields[k]["label"] for k in fields])

    for key in fields:
        label = fields[key]["label"]

        if st.button(f"🎤 {label}"):

            tamil_prompt = get_tamil_prompt(label)

            tamil_text = get_voice_input(tamil_prompt)

            if tamil_text:
                english_text = translate_text(tamil_text)
                st.session_state.form_data[key] = english_text

                st.write("தமிழில்:", tamil_text)
                st.write("ஆங்கிலத்தில்:", english_text)

    st.subheader("Filled Data")
    st.write(st.session_state.form_data)

    if st.button("Generate PDF"):
        uploaded_pdf.seek(0)

        create_pdf(uploaded_pdf, st.session_state.form_data, fields)

        with open("filled_form.pdf", "rb") as f:
            st.download_button(
                "⬇ Filled PDF Download",
                f,
                file_name="filled_form.pdf"
            )