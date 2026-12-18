# Chase Web Scraper & AI Chatbot

A Python-based web scraping and AI chatbot project that extracts visible text from a Chase credit card webpage and uses a Large Language Model (LLM) through the Groq API to answer questions about the extracted content.

## Overview

This project combines web scraping with an LLM-powered question-answering system.

It uses Python's Requests and BeautifulSoup libraries to retrieve and parse webpage HTML. The extracted text is saved in `chase_page.txt`.

The chatbot loads this scraped content and sends it along with the user's questions to a Groq-hosted LLM.

## Technologies Used

- Python
- Requests
- BeautifulSoup4
- Groq API
- Groq Python SDK
- python-dotenv

## Features

### Web Scraping
- Sends an HTTP GET request to the target webpage.
- Parses HTML using BeautifulSoup.
- Removes script and style elements.
- Extracts visible text content.
- Saves extracted content in a UTF-8 encoded text file.

### AI Chatbot
- Connects Python to an LLM using the Groq API.
- Loads scraped webpage content as context.
- Answers user questions using the provided context.
- Uses instructions to avoid assumptions when information is unavailable.


## Project Structure

```text
chase_web_scraper/
├── scraper.py
├── chatbot.py
├── requirements.txt
├── README.md
└── .gitignore
```

**Note:** `chase_page.txt` is generated when the scraper runs. The `.env` file stores the API key and must not be committed to GitHub.

## Installation

1. Clone the repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Navigate to the project directory:

   ```bash
   cd chase_web_scraper
   ```

3. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv venv
   ```

   Windows PowerShell:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

4. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Create a `.env` file in the project root directory and add your Groq API key:

```text
Groq_api_key=YOUR_GROQ_API_KEY
```

Replace `YOUR_GROQ_API_KEY` with your actual API key.

Never share or commit your API key.

## Usage

### 1. Run the web scraper

```bash
python scraper.py
```

The extracted webpage content will be saved in:

```text
chase_page.txt
```

### 2. Run the AI chatbot

```bash
python chatbot.py
```

Enter your questions in the terminal. Type `exit` to close the chatbot.

## How It Works

1. Requests fetches the target webpage HTML.
2. BeautifulSoup parses the HTML and extracts its text content.
3. The extracted text is saved in `chase_page.txt`.
4. The chatbot loads the scraped content into Python.
5. The user's question and webpage context are sent to the Groq API.
6. The LLM generates an answer based on the provided context.
7. Each question is processed independently.

## Limitations

- The scraper processes HTML returned by the HTTP request. It does not execute JavaScript or extract content loaded dynamically after the initial page response.
- The chatbot's answers depend on the content extracted by the scraper.
- The system prompt encourages context-based answers but cannot completely eliminate incorrect or unsupported LLM responses.
- Conversation history is not maintained between questions.
- Groq API usage is subject to the provider's model availability and usage limits.

## Developed by

Ankan Kargupta