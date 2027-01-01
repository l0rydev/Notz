from pathlib import Path
import os
import mimetypes
import uuid
import base64

from openai import OpenAI
from dotenv import load_dotenv

ALLOWED_EXTENSIONS = [".png", ".jpg", ".jpeg"]

load_dotenv()
SESSION_ID = "ses_" + uuid.uuid4().hex
CLIENT = OpenAI(
    api_key=os.getenv("OPENCODE_API_KEY"),
    base_url="https://opencode.ai/inference/go/openai/v1",
    default_headers={
        "x-opencode-session": SESSION_ID,
        "User-Agent": "notz/1.0",
    }
    )

def main():
    f_path = Path(input("Enter file path: ").strip('\'"')).expanduser()

    file_to_encode = check_file_path(f_path)
    encoded_file = encode_file(file_to_encode)
    image_url = get_image_data_url(file_to_encode, encoded_file)
    response_text = get_response(image_url)
    organize_in_md(response_text)



def check_file_path(file_path):
    if file_path.is_file() and file_path.suffix.lower() in ALLOWED_EXTENSIONS:
        return file_path

def encode_file(file_path):
    with open(file_path, "rb") as file:
        raw_bytes = file.read()
    
    encoded_string = base64.b64encode(raw_bytes).decode("utf-8")
    return encoded_string

def get_image_data_url(file_path, encoded_string):
    file_type = mimetypes.guess_type(file_path)[0]
    
    image_data_url = f"data:{file_type};base64,{encoded_string}"
    return image_data_url

def get_response(image_data_url):
    response = CLIENT.chat.completions.create(
        model="deepseek-v4.1-flash",
        messages=[{"role": "system", "content": "Trascrivi esclusivamente il testo che vedi in ordine in un unico paragrafo, non interpretare, aggiungere, o togliere nulla, segna [non chiaro] dove non comprendi una cosa, ma lavora per comprendere TUTTO ciò che è nelle tue naturali possibilità"},
                  {"role": "user", "content": [
                    {"type": "text", "text": "che cosa vedi?"},
                    {"type": "image_url", "image_url": {"url": image_data_url}}
                    ]
                    }
                    ]
    )

    return response.choices[0].message.content

def organize_in_md(response_text):
    with open("output.md", "w", encoding="utf-8") as file:
        file.write(response_text)

if __name__ == '__main__':
    main()
