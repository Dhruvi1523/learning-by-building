import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

email_text = """
Subject: Client Presentation Update

Hi,

Can you send me a quick update on the client presentation by tomorrow morning?
I need to review it before the meeting on Friday.

Also, if there are any issues with the slides, let me know.

Thanks,
Maya
"""

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": (
                "You are an AI email assistant. "
                "Your task is to write clear, useful, and realistic email replies. "
                "Only use information from the original email. "
                "Do not invent facts, dates, promises, or attachments. "
                "Keep the writing natural and professional."
            )
        },
        {
            "role": "user",
            "content": f"""
            Read the email below and generate 3 reply options.

            Goal:
            - Help the user reply quickly.
            - Keep each reply realistic and relevant to the email.

            Instructions:
            1. Write exactly 3 reply options.
            2. Label them as:
            - Option 1: Short
            - Option 2: Professional
            - Option 3: Friendly
            3. Keep each reply concise.
            4. Do not add information that is not in the email.
            5. If the sender asks for something, address it directly.
            6. Do not use placeholders like [Name] unless absolutely necessary.

            Original email:
            {email_text}

            Output format:

            Option 1: Short
            <reply>

            Option 2: Professional
            <reply>

            Option 3: Friendly
            <reply>
            """
        }
    ],
    temperature=0.4,
    max_tokens=400
)

print(response.choices[0].message.content)