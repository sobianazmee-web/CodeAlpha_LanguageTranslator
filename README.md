# Language Translator

A simple Streamlit app for translating text with the free MyMemory Translation API.

## Features

- Translate between English, Hindi, Telugu, Urdu, Tamil, French, and Spanish.
- Choose a source and target language.
- Clear the translated text at any time.
- Validate input and report connection or translation-service errors.

The MyMemory API accepts up to 500 characters per request. Text is sent to the
third-party translation service to provide translations; do not submit sensitive
or confidential content.

## Requirements

- Python 3.9 or newer
- An internet connection

## Run locally

1. Clone this repository and open its folder.
2. (Recommended) Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Start the app:

   ```powershell
   python -m streamlit run app.py
   ```

Streamlit will print a local URL to open in your browser.

## Run tests

```powershell
python -m unittest discover -s tests
```
