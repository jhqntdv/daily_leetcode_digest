import os
import json
import re
from datetime import datetime, timezone
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

LOG_FILE = "README.md"


def get_existing_problems():
    skip = ('.venv', '.git', '.github', '.agents', '__pycache__')
    return [
        os.path.normpath(os.path.join(r, f)).replace('\\', '/')
        for r, _, fs in os.walk('.') if not any(s in r for s in skip)
        for f in fs if f.endswith('.py') and f != 'generate_daily_problem.py'
    ]


def log_generation(tag, filename, model_name, tier, attempts):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    header = "\n## Generation Log\n\n| # | Date & Time | Topic | Question | Model Used | Tier | Attempts |\n| :---: | :--- | :--- | :--- | :--- | :--- | :---: |\n"
    content = open(LOG_FILE, "r", encoding="utf-8").read() if os.path.exists(LOG_FILE) else ""
    if "## Generation Log" not in content:
        content += header
    count = sum(1 for line in content.splitlines() if line.startswith("|") and not line.startswith(("| #", "| :-"))) + 1
    content += f"| {count} | {now} | {tag} | `{filename}` | {model_name} | {tier} | {attempts} |\n"
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Logged #{count} to {LOG_FILE}")


def call_gemini(client, model_name, system_instruction):
    try:
        from google.genai import types

        return client.models.generate_content(
            model=model_name,
            contents='Give me my daily LeetCode problem.',
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                response_mime_type="application/json",
                temperature=0.5
            )
        )
    except Exception as e:
        print(f"Failed with {model_name}: {e}")
        return None


def parse_problem_response(response_text):
    if not isinstance(response_text, str) or not response_text.strip():
        raise ValueError("Model response is empty")

    text = response_text.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if len(lines) >= 3 and lines[-1].strip() == "```":
            text = "\n".join(lines[1:-1]).strip()

    data = json.loads(text, strict=False)
    if not isinstance(data, dict):
        raise ValueError("Model response must be a JSON object")

    tag = data.get("tag")
    filename = data.get("filename")
    content = data.get("content")
    if not all(isinstance(value, str) and value.strip() for value in (tag, filename, content)):
        raise ValueError("Response must include non-empty string fields: tag, filename, and content")

    tag = tag.strip()
    filename = filename.strip().replace("\\", "/")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", tag):
        raise ValueError(f"Invalid problem tag: {tag!r}")

    # Some responses include the tag in both fields (tag="array",
    # filename="array/problem.py"); keep the file in the tag folder once.
    prefix = f"{tag}/"
    if filename.startswith(prefix):
        filename = filename[len(prefix):]
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*\.py", filename):
        raise ValueError(f"Invalid problem filename: {filename!r}")

    return {"tag": tag, "filename": filename, "content": content}


def generate_problem(endpoints, system_instruction):
    total_attempts = 0
    invalid_responses = []
    for tier, client, models in endpoints:
        print(f"Trying {tier} endpoint...")
        for model in models:
            total_attempts += 1
            print(f"Calling with {model}...")
            response = call_gemini(client, model, system_instruction)
            if response is None:
                continue
            try:
                data = parse_problem_response(getattr(response, "text", None))
            except (TypeError, ValueError) as error:
                print(f"Invalid response from {model}: {error}")
                invalid_responses.append(f"{model}: {error}")
                continue

            print(f"Successfully generated with {model}!")
            return data, model, tier, total_attempts

    message = "All models failed across AI Studio and Vertex endpoints."
    if invalid_responses:
        message += " Invalid responses: " + "; ".join(invalid_responses)
    raise RuntimeError(message)


def get_available_filepath(tag, filename):
    os.makedirs(tag, exist_ok=True)
    base, ext = os.path.splitext(filename)
    filepath = os.path.join(tag, filename)
    variation = 1
    while os.path.exists(filepath):
        suffix = "_variation" if variation == 1 else f"_variation_{variation}"
        filepath = os.path.join(tag, f"{base}{suffix}{ext}")
        variation += 1
    return filepath


def main():
    api_key_1, api_key_2 = os.environ.get("GEMINI_API_KEY"), os.environ.get("GEMINI_API_KEY2")
    if not api_key_1 and not api_key_2:
        raise ValueError("Neither GEMINI_API_KEY nor GEMINI_API_KEY2 is set")

    from google import genai

    skill_path = ".agents/skills/daily-leetcode/SKILL.md"
    skill_content = open(skill_path, "r", encoding="utf-8").read() if os.path.exists(skill_path) else "Generate a random LeetCode problem (Easy/Medium)."
    existing = get_existing_problems()
    existing_str = "\n".join(f"- {p}" for p in existing) if existing else "None"

    system_instruction = f"""
    You are an automated LeetCode agent running in GitHub Actions.
    {skill_content}
    
    DE-DUPLICATION & VARIATION GUIDELINES:
    Previously generated problems in this repository:
    {existing_str}

    1. NO EXACT DUPLICATES: Do not output an identical problem with the same description and signature as any problem listed above.
    2. VARIATIONS ARE ENCOURAGED: You may generate variations or follow-ups (different return type e.g. bool/list/count, sorted vs unsorted, duplicates, 3Sum, etc.).
    3. UNIQUE FILENAME: Use a descriptive filename reflecting variations (e.g. `two_sum_boolean.py`, `two_sum_sorted.py`).

    CRITICAL INSTRUCTION: Output ONLY a valid JSON object matching schema:
    {{"tag": "folder_name", "filename": "problem_name.py", "content": "starter code with docstring and test block"}}
    """

    endpoints = []
    if api_key_1:
        endpoints.append(("AI Studio", genai.Client(api_key=api_key_1), ['gemini-3.5-flash', 'gemini-3.6-flash', 'gemini-3.7-flash', 'gemini-3.8-flash']))
    if api_key_2:
        endpoints.append(("Vertex", genai.Client(vertexai=True, project=os.environ.get("GOOGLE_CLOUD_PROJECT"), location=os.environ.get("GOOGLE_CLOUD_LOCATION", "us-central1"), api_key=api_key_2), ['gemini-2.5-flash', 'gemini-2.5-flash-lite']))

    data, successful_model, tier_used, total_attempts = generate_problem(
        endpoints, system_instruction
    )
    tag, filename = data["tag"], data["filename"]
    filepath = get_available_filepath(tag, filename)
    filename = os.path.basename(filepath)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(data["content"])
    print(f"Successfully created {filepath}")

    log_generation(tag, filename, successful_model, tier_used, total_attempts)

if __name__ == "__main__":
    main()
