## 📖 How to Use

APISynapse is designed to be flexible. You can provide documentation in three ways:

### Step 1: Data or Public Links (The "Smart" Input)
**Best for:** Known public APIs or raw documentation text.
- **Option A:** Paste the **URL** of a public Swagger page (e.g., `https://catfact.ninja/#/`). Gemini's intelligence will often recognize the API and generate code immediately.
- **Option B:** Paste the **Raw Text** (Ctrl+A, Ctrl+C) from any documentation site. This is the "Full-Proof" method for private or custom APIs.

### Step 2: Direct JSON Link (The "Scraper" Input)
**Best for:** Raw `swagger.json` or `openapi.json` files.
- Paste the direct URL to the API's JSON data.
- The app's internal engine will fetch, clean, and process the data directly from the source.

### Step 3: Choose Your Persona & Generate
- **cURL:** Get a clean list of endpoints for quick data fetching and smoke tests.
- **Playwright:** Get a full TypeScript test suite with Positive, Negative, and Edge Case scenarios.

---
## 🛠️ Local Setup
1. **Clone:** `git clone https://github.com/shsri-99/qa-api-generator-ai.git`
2. **Install:** `pip install -r requirements.txt`
3. **Secrets:** Create a `.env` file with your `GEMINI_API_KEY`.
4. **Run:** `streamlit run app.py`
