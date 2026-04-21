import requests
from bs4 import BeautifulSoup
import re
import google.generativeai as genai


def scrape_url(url):
    """Fetches and cleans text from a URL with a browser disguise."""
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
        }
        if "restful-booker" in url and "index.html" in url:
            url = url.replace("index.html", "swagger.json")

        r = requests.get(url, headers=headers, timeout=10)
        r.raise_for_status()

        if 'text/html' in r.headers.get('Content-Type', '').lower():
            soup = BeautifulSoup(r.text, 'html.parser')
            for tag in soup(["script", "style", "nav", "footer"]):
                tag.decompose()
            text = soup.get_text(separator=' ')
            return re.sub(r'\s+', ' ', text).strip()
        else:
            return r.text
    except Exception as e:
        raise Exception(f"Failed to read website: {str(e)}")


def generate_api_code(api_key, mode, base_url, doc_data):
    """Generates code using Gemini 3 with mode-specific testing strategies."""
    try:
        genai.configure(api_key=api_key)

        # RESTORED: Back to the latest Gemini 3 Flash Preview
        model = genai.GenerativeModel('gemini-3-flash-preview')

        if "cURL" in mode:
            instructions = """
            PERSONA: API Scout.
            GOAL: Provide exactly ONE clean curl command for every unique endpoint found.
            RULES: 
            - Do not create test cases or variations.
            - Just "See endpoint -> Create curl".
            - Include all required headers and a basic valid body if needed.
            - Format: # [Endpoint Name] followed by the curl command.
            """
        else:
            instructions = """
            PERSONA: Senior QA Automation Engineer.
            GOAL: Create a robust Playwright test suite in TypeScript.
            RULES:
            - For every endpoint, write THREE test cases:
                1. Positive (200 OK with valid data).
                2. Negative (e.g., 400/401 with missing or invalid data).
                3. Edge Case (e.g., empty strings, very long inputs, or boundary values).
            - Use @playwright/test syntax.
            - Include assertions for status codes and response bodies.
            """

        prompt = f"""
        {instructions}

        STRICT GLOBAL RULES:
        1. EXCLUSIVITY: ONLY output code for {mode}. Do not mix formats.
        2. DATA INTEGRITY: Use real values, headers, and tokens found in the documentation.
        3. Base URL: {base_url if base_url else 'Use the one in the docs'}

        DATA TO PROCESS:
        {doc_data[:18000]}
        """

        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        if "429" in str(e) or "quota" in str(e).lower():
            raise Exception("⏳ QUOTA EXCEEDED: Gemini 3 is busy. Please wait 60 seconds.")
        raise e