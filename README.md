# Chase Web Scraper

A simple Python web scraping project that extracts visible text content from a Chase credit card webpage and saves it into a text file.

# Overview

This project uses Python's Requests and BeautifulSoup libraries to retrieve and parse webpage HTML.

It removes script and style elements, extracts the remaining text content, and saves the extracted text into `chase_page.txt`.

# Technologies Used

- Python
- Requests
- BeautifulSoup4

# Project Structure

chase-web-scraper/
├── scraper.py
├── requirements.txt
├── README.md
└── .gitignore


# Features

- Sends an HTTP GET request to the target webpage.
- Parses HTML using BeautifulSoup.
- Removes script and style elements.
- Extracts text content from the webpage.
- Saves the extracted text in a UTF-8 encoded text file.

# Installation

1. Clone this repository:

   git clone YOUR_REPOSITORY_URL

2. Navigate to the project directory:

   cd chase-web-scraper

3. Install the required dependencies:

   pip install -r requirements.txt


# Usage

Run the scraper:

    python scraper.py

After successful execution, the extracted webpage text will be saved in:

    given page name.txt

# How it works

1. Requests fetches the webpage HTML.
2. BeautifulSoup parses the HTML.
3. Script and style elements are removed.
4. The remaining text is extracted using `get_text()`.
5. The extracted content is written to a text file.

# Limitations

This scraper processes the HTML returned by the HTTP request. It does not execute JavaScript or extract content that is loaded dynamically after the initial page response.

## Developed by
Ankan Kargupta