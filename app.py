# Simple CLI for AI Marketing Content Generator
# Beginner-friendly, clear function names and comments

import os
import argparse
import textwrap
import sys

try:
    import openai
except Exception:
    openai = None  # We'll handle absence if user wants to run mock mode


def get_openai_api_key():
    """
    Read the OpenAI API key from the environment variable OPENAI_API_KEY.
    Return None if not set.
    """
    return os.getenv("OPENAI_API_KEY")


def build_prompt(content_type: str, product_name: str, details: str, tone: str, count: int = 3) -> str:
    """
    Build a clear, simple prompt for the LLM depending on the content type.
    """
    base = (
        f"You are an experienced marketing copywriter. "
        f"Write {content_type} for the product named '{product_name}'. "
        f"Tone: {tone}. "
    )
    if details:
        base += f"Details about the product: {details}. "

    if content_type == "product description":
        base += "Produce a short (2-4 sentence) product description that highlights benefits and use-cases."
    elif content_type == "ad copy":
        base += "Produce 2 variations of short ad copies (one-liners or 1-2 short sentences) suitable for social media."
    elif content_type == "email subject lines":
        base += f"Produce {count} catchy email subject lines aimed at improving open rates. Keep them short (under 8 words)."
    else:
        base += "Write helpful marketing copy."

    return base


def call_openai_chat(prompt: str, model: str = "gpt-3.5-turbo", max_tokens: int = 200):
    """
    Call the OpenAI ChatCompletion API and return the assistant text.
    """
    if openai is None:
        raise RuntimeError("openai package is not installed. Install from requirements.txt or run with --mock.")

    api_key = get_openai_api_key()
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not found in environment. Set OPENAI_API_KEY or use --mock.")

    openai.api_key = api_key

    response = openai.ChatCompletion.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a helpful marketing assistant."},
            {"role": "user", "content": prompt},
        ],
        max_tokens=max_tokens,
        temperature=0.8,
    )
    # Extract assistant reply
    return response.choices[0].message.content.strip()


def mock_generate(content_type: str, product_name: str, details: str, tone: str, count: int = 3) -> str:
    """
    A deterministic local mock generator for environments without API keys.
    Useful for testing and demos.
    """
    if content_type == "product description":
        return (
            f"{product_name}: A {tone} solution that {(' '.join(details.split()[:10]) + '...') if details else 'solves customer needs with clear benefits.'} "
            "Perfect for customers who want value and simplicity."
        )
    elif content_type == "ad copy":
        return (
            f"Ad 1: Try {product_name} today — the friendly choice for busy people.\n"
            f"Ad 2: {product_name}: small change, big results."
        )
    elif content_type == "email subject lines":
        subjects = [
            f"{product_name} — limited offer",
            f"See how {product_name} helps you",
            f"Don't miss out on {product_name}"
        ]
        return "\n".join(subjects[:count])
    else:
        return "Sample marketing text for demo."


def generate_marketing_content(content_type: str, product_name: str, details: str, tone: str, count: int = 3, use_mock: bool = False):
    """
    Public function to generate marketing content.
    If use_mock is True, returns a canned output without calling OpenAI.
    """
    prompt = build_prompt(content_type, product_name, details, tone, count)
    if use_mock:
        return mock_generate(content_type, product_name, details, tone, count)
    else:
        # Call the OpenAI API
        return call_openai_chat(prompt)


def parse_args():
    """
    Parse command line arguments. Very explicit and beginner-friendly.
    """
    parser = argparse.ArgumentParser(
        description="Simple AI Marketing Content Generator (CLI)."
    )
    parser.add_argument(
        "--type",
        choices=["product", "ad", "email"],
        required=True,
        help="Type of marketing content: 'product' (product description), 'ad' (ad copy), or 'email' (email subject lines).",
    )
    parser.add_argument("--name", required=True, help="Product or service name.")
    parser.add_argument("--details", default="", help="Short product details (features, target audience).")
    parser.add_argument("--tone", default="friendly", help="Tone of voice (e.g., friendly, professional, playful).")
    parser.add_argument("--count", type=int, default=3, help="Number of items to generate (only for email subject lines).")
    parser.add_argument(
        "--mock",
        action="store_true",
        help="Use a local mock generator instead of calling OpenAI API. Helpful for demos when no API key is set.",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    mapping = {
        "product": "product description",
        "ad": "ad copy",
        "email": "email subject lines",
    }
    content_type = mapping[args.type]

    # If user didn't set API key and did not ask for mock, prompt them
    api_key = get_openai_api_key()
    if not api_key and not args.mock:
        print("Warning: OPENAI_API_KEY is not set. Use --mock to run without an API key, or set the environment variable.")
        print("Example (Linux/macOS): export OPENAI_API_KEY='sk-...'\n")
        # Continue but ask whether they want to proceed in mock mode
        answer = input("Proceed in mock mode? (y/n) ").strip().lower()
        if answer != "y":
            print("Exiting. Set OPENAI_API_KEY and try again, or run with --mock.")
            sys.exit(1)
        use_mock = True
    else:
        use_mock = args.mock or (api_key is None)

    try:
        result = generate_marketing_content(
            content_type=content_type,
            product_name=args.name,
            details=args.details,
            tone=args.tone,
            count=args.count,
            use_mock=use_mock,
        )
        print("\n--- Generated Marketing Content ---\n")
        print(textwrap.dedent(result))
        print("\n----------------------------------\n")
    except Exception as e:
        print("Error generating content:", e)
        sys.exit(1)


if __name__ == "__main__":
    main()
