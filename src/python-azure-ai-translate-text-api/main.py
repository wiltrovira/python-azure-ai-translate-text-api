from dotenv import load_dotenv
from pathlib import Path
import os
import requests

# import json


def main():
    global translator_endpoint
    global cog_key
    global cog_region

    try:
        # Get Configuration Settings
        ENV_PATH = Path(__file__).resolve().parent / ".env"  # Path to .env file
        load_dotenv(dotenv_path=ENV_PATH)  # Load .env file

        cog_key = os.getenv("COG_SERVICE_KEY")  # Translator resource key
        cog_region = os.getenv("COG_SERVICE_REGION")  # Translator resource region
        translator_endpoint = os.getenv(
            "COG_SERVICE_ENDPOINT"
        )  # Translator endpoint URL

        # Analyze each text file in the reviews folder
        reviews_folder = "reviews"
        BASE_DIR = Path(__file__).resolve().parent  # Get the current directory
        reviews_folder = (
            BASE_DIR / reviews_folder
        )  # Create the full path to the reviews folder

        print("CWD:", os.getcwd())  # Print the current working directory for debugging
        print(
            "Reviews Folder:", reviews_folder
        )  # Print the reviews folder path for debugging

        for (
            file_path
        ) in (
            reviews_folder.iterdir()
        ):  # Iterate through each file in the reviews folder
            # Read the file contents
            if file_path.is_file():  # Ensure it's a file
                print("\n-------------\n" + file_path.name)
                text = file_path.read_text(encoding="utf8")  # Read the file content
                print("\n" + text)

                # Detect the language
                language = GetLanguage(text)
                print("\nLanguage:", language)

                # Traducir si no es español
                if language != "es":
                    translation = Translate(text, language)
                    print("\nTranslation:\n{}".format(translation))

    except Exception as ex:
        print(ex)


def GetLanguage(text):
    # Default language is English
    language = "en"

    # Use the Translator detect function
    # Use the Azure AI Translator detect function
    path = "/detect"
    url = translator_endpoint + path

    # Build the request
    params = {"api-version": "3.0"}

    headers = {
        "Ocp-Apim-Subscription-Key": cog_key,
        "Ocp-Apim-Subscription-Region": cog_region,
        "Content-type": "application/json",
    }

    body = [{"text": text}]

    # Send the request and get response
    request = requests.post(url, params=params, headers=headers, json=body)
    response = request.json()

    # Parse JSON array and get language
    language = response[0]["language"]

    # Return the language
    return language


def Translate(text, source_language):
    translation = ""

    # Use the Azure AI Translator translate function
    path = "/translate"
    url = translator_endpoint + path

    # Build the request
    params = {
        "api-version": "3.0",
        "from": source_language,
        "to": ["es"],
    }  # Translate to Spanish

    headers = {
        "Ocp-Apim-Subscription-Key": cog_key,
        "Ocp-Apim-Subscription-Region": cog_region,
        "Content-type": "application/json",
    }

    body = [{"text": text}]

    # Send the request and get response
    request = requests.post(url, params=params, headers=headers, json=body)
    response = request.json()

    # Parse JSON array and get translation
    translation = response[0]["translations"][0]["text"]

    # Return the translation
    return translation


if __name__ == "__main__":
    main()
