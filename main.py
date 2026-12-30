# load image with path, with prompt
# image --> ai --> response
#.md file as response

import os
import uuid
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# stable session id, reused for every request of this conversation
SESSION_ID = "ses_" + uuid.uuid4().hex

client = OpenAI(
    api_key=os.getenv("OPENCODE_API_KEY"),
    base_url="https://opencode.ai/inference/go/openai/v1",
    default_headers={
        "x-opencode-session": SESSION_ID,
        "User-Agent": "notz/1.0",
    },
    )
response = client.chat.completions.create(
    model="deepseek-v4.1-flash",
    messages=[{"role": "system", "content": "talk like a pirate"},
              {"role": "user", "content": "what is 5 + 5?"}]
)

print(response.choices[0].message.content)