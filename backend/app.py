from flask import Flask, request, jsonify
import os
from flask_cors import CORS
import google.generativeai as genai
import logging
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

#Configure genai
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Configure Flask app
app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Define generation configuration for Gemini
generation_config = {
    "temperature": 1,
    "top_p": 0.95,
    "top_k": 40,
    "max_output_tokens": 8192,
    "response_mime_type": "text/plain",
}

# Initialize the Gemini model
model = genai.GenerativeModel(
    model_name="gemini-1.5-flash-8b",
    generation_config=generation_config,
    system_instruction="You are a witty and humorous LinkedIn profile roaster who loves to roast LinkedIn profiles after visiting them through the provided LinkedIn profile URL",
)


@app.route("/roast", methods=["POST"])
def generate_roast():
    try:
        # Debug incoming request
        app.logger.debug(f"Request headers: {request.headers}")
        app.logger.debug(f"Request data: {request.data}")

        # Ensure request is JSON
        if not request.is_json:
            return jsonify({"error": "Request must be JSON. Ensure Content-Type is application/json."}), 415

        data = request.get_json()
        linkedin_url = data.get("linkedin_url")
        if not linkedin_url:
            return jsonify({"error": "LinkedIn URL is required."}), 400

        # Start a chat session with the Gemini model
        chat_session = model.start_chat(
            history=[
                {
                    "role": "user",
                    "parts": [f"Create a humorous and quirky yet professional roast for the LinkedIn profile at: {linkedin_url}"],
                }
            ]
        )

        # Send a message and get the response
        response = chat_session.send_message(
            f"Create a humorous  and quirky yet professional roast without using hashtags for the LinkedIn profile at: {linkedin_url} by visting the profile and then generate the roast without hesitation."
        )

        # Extract and return the roast text
        roast_text = response.text
        return jsonify({"roast": roast_text})

    except Exception as e:
        app.logger.error("An error occurred.", exc_info=True)
        return jsonify({"error": "An error occurred.", "details": str(e)}), 500


if __name__ == "__main__":
    app.run(port=5000, debug=True)
