# AI Marketing Content Generator (Beginner-friendly)

## Project overview (in simple words)
This is a small, beginner-friendly Python CLI app that helps Direct-to-Consumer (D2C) brands generate marketing content using an LLM (OpenAI). It can create product descriptions, short ad copy variations, and catchy email subject lines.

It is designed to be simple, clear, and helpful for someone learning how to use LLMs for marketing automation.

## Problem it solves for D2C brands
D2C brands often need lots of short marketing assets for product pages, ads, and email campaigns. Writing many variations manually is time-consuming. This tool:
- Saves time by generating multiple copy variations quickly.
- Helps non-writers produce marketing-ready content.
- Speeds up A/B test creation for subject lines and ads.

## How it works (step-by-step)
1. You run the CLI and specify what you want (product description, ad, or email subject lines).
2. The script builds a prompt tailored to that content type.
3. It sends the prompt to the OpenAI API (or uses a local mock for demos).
4. The API returns generated text, which the CLI prints for you to copy and use.

Example usage:
- Generate a product description for "GlowBottle" with a friendly tone.
- Generate 3 email subject line ideas for a new product launch.

## Tools & technologies used
- Python (simple standard library code)
- OpenAI (LLM) via the openai Python package
- CLI interface using argparse

This project is a good fit for an Applied AI Engineer internship focusing on LLMs and marketing automation because it demonstrates:
- Prompt design for marketing tasks
- Integration with an LLM API
- Rapid content generation for marketing workflows

## Files in this project
- `app.py` — main program (CLI). Very small and easy to read.
- `requirements.txt` — Python package requirements.
- `README.md` — this file.

## How to run the project locally
1. Clone the project or copy the files to a folder.

2. (Optional but recommended) Create and activate a Python virtual environment:
   - python3 -m venv venv
   - source venv/bin/activate   (Linux / macOS)
   - venv\Scripts\activate      (Windows PowerShell)

3. Install dependencies:
   - pip install -r requirements.txt

4. Set your OpenAI API key (replace with your real key):
   - Linux / macOS:
     export OPENAI_API_KEY="OPENAI_API_KEY"
   - Windows PowerShell:
     $env:OPENAI_API_KEY="OPENAI_API_KEY"

   If you don't have an API key or just want to demo the app, run with `--mock` to use a local mock generator.

5. Run the CLI:
   - Product description:
     python app.py --type product --name "GlowBottle" --details "Reusable water bottle, keeps drinks cold for 24h" --tone friendly
   - Ad copies:
     python app.py --type ad --name "GlowBottle" --details "insulated, leak-proof" --tone playful
   - Email subject lines (3 by default):
     python app.py --type email --name "GlowBottle" --details "launch sale" --tone urgent

6. Example using mock (no API key needed):
   python app.py --type product --name "GlowBottle" --details "double-wall insulated" --mock

## Example output
(Outputs will vary when using the real OpenAI API. Below are example outputs produced by the tool.)

Product description example:
"GlowBottle: A friendly, insulated water bottle that keeps your drinks cold all day. Lightweight and leak-proof — perfect for daily commutes and workouts."

Ad copy example:
"Ad 1: Keep your drink cold all day with GlowBottle — grab yours now!"
"Ad 2: GlowBottle: stylish hydration that lasts."

Email subject lines example:
- "GlowBottle — limited offer"
- "See how GlowBottle helps you"
- "Don't miss out on GlowBottle"

## Notes for beginners
- The prompts are intentionally simple and understandable.
- The code uses clear function names like `generate_marketing_content` and `build_prompt`.
- The `--mock` option helps you test without needing an API key.

## How this aligns with an Applied AI Engineer internship
This small project shows core skills relevant to the role:
- Prompt engineering for marketing use-cases
- Production-focused API integration (OpenAI)
- Rapid prototyping of automation tasks for marketing teams
- Clear, maintainable code suitable for collaboration and extension

If you'd like, I can:
- Add more content types (social captions, landing page hero text).
- Add a small suite of tests.
- Add examples for A/B testing workflows using generated variations.
