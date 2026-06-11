import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

text = """
The stock market declined 2.3% today due to rising interest rates. 
Federal Reserve announced a 0.5% rate increase, which investors had not anticipated. 
Tech stocks fell the hardest, with Apple down 3.1%, Microsoft down 2.8%, and Google down 2.5%. 
Energy stocks were the only sector that gained, rising 1.2% as oil prices increased to $85 per barrel. 
Analysts predict continued volatility next week as more economic data is released.
"""

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": "You are an expert summarizer. Your job is to extract the most important information from text and present it concisely in 3 bullet points. Each bullet should be 1-2 sentences maximum. Focus on key facts, main ideas, and actionable insights. Avoid fluff or repetition."
        },
        {
            "role": "user",
            "content": f"""Summarize the following text in exactly 3 bullet points:

Rules:
1. Each bullet = 1-2 sentences max
2. Focus on key facts and main ideas
3. No repetition between bullets
4. Make each bullet actionable or informative
5. Use plain language, no jargon

Text to summarize:
{text}

Output format (exactly 3 bullets):
- Bullet 1
- Bullet 2
- Bullet 3
"""
        }
    ],
    temperature=0.2,  # Lower temperature = more consistent, focused output
    max_tokens=300    # Prevent overly long responses
)

print(response.choices[0].message.content)