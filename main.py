import os
import uuid
import base64

from openai import OpenAI

from dotenv import load_dotenv
load_dotenv()

from pathlib import Path
import mimetypes

allowed_extensions = [".png", ".jpg", ".jpeg"]


SESSION_ID = "ses_" + uuid.uuid4().hex
CLIENT = OpenAI(
    api_key=os.getenv("OPENCODE_API_KEY"),
    base_url="https://opencode.ai/inference/go/openai/v1",
    default_headers={
        "x-opencode-session": SESSION_ID,
        "User-Agent": "notz/1.0",
    },
    )

file_path = Path(input("Enter file path: ").strip('\'"')).expanduser()

def get_file_path():
    if file_path.is_file() and file_path.suffix.lower() in allowed_extensions:
        return file_path

def encode_file():
    with open(get_file_path(), "rb") as file:
        raw_bytes = file.read()
    
    encoded_string = base64.b64encode(raw_bytes).decode("utf-8")
    return encoded_string

def get_prompt_content():
    file_type = mimetypes.guess_type(get_file_path())[0]
    
    prompt_content = f"data:{file_type};base64,{encode_file()}"
    return prompt_content

def get_response():
    response = CLIENT.chat.completions.create(
        model="deepseek-v4.1-flash",
        messages=[{"role": "system", "content": ""},
                  {"role": "user", "content": [
                    {"type": "text", "text": "what do you see?"},
                    {"type": "image_url", "image_url": {"url": get_prompt_content()}}
                    ]
                    }
                    ]
    )

    return response

get_file_path()
encode_file()
get_prompt_content()
print(get_response().choices[0].message.content)