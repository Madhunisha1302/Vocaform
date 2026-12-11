# VocaForm – AI-Powered Voice-Based PDF Form Filling System

**VocaForm** is an AI-powered application that simplifies digital form completion through Tamil voice input. The system uses speech recognition and language translation to convert spoken Tamil information into English and automatically populate the corresponding fields in PDF forms.

The application aims to improve accessibility and reduce the manual effort involved in filling out English-based digital forms, particularly for Tamil-speaking users.

---

## 1. Project Overview

Traditional digital form-filling systems require users to manually enter information, often creating language and accessibility barriers.

VocaForm addresses this challenge by introducing a voice-driven approach that enables users to provide information in Tamil. The application processes the spoken input, translates it into English, identifies relevant PDF form fields, and generates a completed PDF document.

## 2. Key Features

- **Tamil Voice Recognition:** Captures spoken information using microphone input and Google Speech Recognition.
- **Language Translation:** Converts recognized Tamil text into English using Google Translator.
- **PDF Field Detection:** Extracts form labels and identifies fillable areas using PDF text extraction.
- **Automated PDF Generation:** Places translated information into the corresponding locations within the PDF.
- **Interactive Interface:** Provides a simple interface for uploading forms, recording responses, and generating documents.
- **PDF Download:** Allows users to download the completed form.

## 3. Technology Stack

| Technology | Application |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web interface |
| SpeechRecognition | Voice input and speech-to-text conversion |
| Google Speech Recognition | Tamil speech recognition |
| Deep Translator | Tamil-to-English translation |
| pdfplumber | PDF text extraction and field identification |
| ReportLab | PDF content generation |
| PyPDF2 | PDF reading, merging, and writing |

## 4. System Workflow

```text
       User Uploads PDF
              |
              v
      PDF Field Detection
              |
              v
       Display Form Fields
              |
              v
       Tamil Voice Input
              |
              v
      Speech Recognition
              |
              v
       Tamil Text Output
              |
              v
       English Translation
              |
              v
       Map Data to Fields
              |
              v
       Generate Completed PDF
              |
              v
        Download PDF
```

## 5. Project Structure

```text
Vocaform/
│
├── app.py
├── 1.webp
├── sample_form (1).json
├── filled_form.pdf
├── output.pdf
└── README.md
```

## 6. Installation and Execution

### Prerequisites

- Python 3.8 or above
- Microphone-enabled device
- Internet connection
- PDF document for processing

### Step 1: Clone the Repository

```bash
git clone https://github.com/Madhunisha1302/Vocaform.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Vocaform
```

### Step 3: Install Dependencies

```bash
pip install streamlit SpeechRecognition deep-translator pdfplumber reportlab PyPDF2
```

**Additional requirement:** Install PyAudio if required for microphone access in your environment.

### Step 4: Launch the Application

```bash
streamlit run app.py
```

### Step 5: Access the Application

Open the local URL provided in the terminal:

```text
http://localhost:8501
```

## 7. Application Usage

1. Launch the VocaForm application.
2. Upload the required PDF form.
3. Allow the application to identify the available form fields.
4. Select the microphone button corresponding to a field.
5. Provide the required information in Tamil.
6. Review the recognized Tamil text and its English translation.
7. Generate the completed PDF.
8. Download the final document.

## 8. Project Objectives

- Develop a voice-based alternative to traditional manual form filling.
- Reduce language barriers in digital documentation.
- Integrate speech recognition and machine translation into a practical application.
- Automate PDF form completion using Python-based technologies.
- Improve accessibility and usability for regional-language users.

## 9. Future Enhancements

- Extend voice recognition support to multiple Indian regional languages.
- Improve PDF field detection for complex and multi-page documents.
- Introduce support for scanned PDFs using OCR technology.
- Implement input validation for mobile numbers, addresses, and other fields.
- Provide multilingual voice prompts.
- Enhance document security and user data protection.

---

*VocaForm demonstrates the practical integration of speech recognition, natural language translation, and PDF automation to make digital documentation more accessible.*
