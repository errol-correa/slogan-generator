import os
from openai import OpenAI
from dotenv import load_dotenv

# ---------------------------------------------------------
# 1. ENV SETUP
# ---------------------------------------------------------

"""
AI Marketing Copy Generator
Shows use of prompt templates and structured prompting
with an OpenAI-compatible API via OpenRouter.
"""

# Load environment variables
load_dotenv()

# Fetch API key
OPENROUTER_KEY = os.getenv("OPENROUTER_API_KEY")

if not OPENROUTER_KEY:
    raise RuntimeError("Missing OPENROUTER_API_KEY in environment variables.")

# Initialize OpenAI client (OpenRouter)
openai_client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_KEY,
)

# Model selection
LLM_MODEL = "openai/gpt-4o-mini"

# ---------------------------------------------------------
# 2. PROMPT TEMPLATES (Reusable)
# ---------------------------------------------------------

"""
prompt_templates define:
- Persona
- Objective
- Background
- Rules
"""

prompt_templates = {
    "utility_copy": """
Persona: You are an experienced SaaS copywriter.
Objective: Generate 3 concise marketing slogans for the product below.

Background:
- Product Name: {product}
- Intended Users: {audience}
- Brand Voice: {tone}

Rules:
- Each slogan must be under 10 words.
- Highlight practical value or pain-point relief.
- Avoid buzzwords or hype.
- Output as a numbered list.
""",

    "viral_social": """
Persona: You are a trendy social media creator.
Objective: Write 3 catchy slogans or captions for the product below.

Background:
- Product Name: {product}
- Intended Users: {audience}
- Brand Voice: {tone}

Rules:
- Include suitable emojis.
- Keep the energy high.
- Do not make misleading claims.
- Stay within 280 characters.
- Output as a numbered list.
"""
}

# ---------------------------------------------------------
# 3. COPY GENERATION FUNCTION
# ---------------------------------------------------------

def create_marketing_copy(template_type, product, audience, tone):
    """
    Creates marketing slogans using a selected prompt template.
    """

    if template_type not in prompt_templates:
        return "Invalid template type selected."

    prompt_text = prompt_templates[template_type].format(
        product=product,
        audience=audience,
        tone=tone
    )

    print(f"[INFO] Generating copy using model: {LLM_MODEL}")

    try:
        result = openai_client.chat.completions.create(
            extra_headers={
                "HTTP-Referer": "https://localhost:3000",
                "X-Title": "AI Prompt Template Demo",
            },
            model=LLM_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "You are an AI assistant that strictly follows instructions."
                },
                {
                    "role": "user",
                    "content": prompt_text
                }
            ]
        )

        return result.choices[0].message.content

    except Exception as error:
        return f"Request failed: {error}"

# ---------------------------------------------------------
# 4. SAMPLE RUNS
# ---------------------------------------------------------

print("CASE 1: Energy Drink Promotion\n")
print(create_marketing_copy(
    template_type="viral_social",
    product="Bolt Energy Drink",
    audience="Gamers and Night Shift Workers",
    tone="Bold, Fast-paced, High Voltage"
))

print("\n" + "=" * 45 + "\n")

print("CASE 2: Accounting Software\n")
print(create_marketing_copy(
    template_type="utility_copy",
    product="QuickBooks for Freelancers",
    audience="Independent Professionals and Small Businesses",
    tone="Reliable, Clear, Professional"
))
