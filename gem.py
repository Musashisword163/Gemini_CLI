import argparse
from google import genai
from dotenv import load_dotenv
import os
import sys

parser = argparse.ArgumentParser(description="A random API tool I made cuz I was bored")
parser.add_argument('query',help='Ask What you want to')
args = parser.parse_args()
question = args.query

load_dotenv()
api = os.environ.get("GEMINI_API_KEY")
if not api:
    print("Cannot find the API key")
    sys.exit()


client =  genai.Client(api_key = api)

response = client.models.generate_content(model='gemini-2.5-flash',contents=question)

print(response.text)