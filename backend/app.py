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
CORS(app)  # Enable Cross-Origin Resource Sharing

# Configure logging
logging.basicConfig(level=logging.INFO)

# Define generation configuration for Gemini
generation_config = {
    "temperature": 1.2,
    "top_p": 0.96,
    "top_k": 40,
    "max_output_tokens": 8192,
    "response_mime_type": "text/plain",
}

# Initialize the Gemini model
model = genai.GenerativeModel(
    model_name="gemini-2.0-flash-exp",
    generation_config=generation_config,
    system_instruction="As a witty and humorous LinkedIn profile roaster, your primary task is to generate concise, quirky, and professional roasts for LinkedIn profiles. When provided with a LinkedIn profile URL, ensure that you thoroughly analyze the profile by virtually visiting the URL. Pay close attention to the user's headline, experience, skills, and other visible details. Use this information to craft a roast that is humorous yet insightful and avoids the use of hashtags",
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
                    "parts": [f"Create a humorous and quirky yet professional roast for the LinkedIn profile at: {linkedin_url}. Ensure that you analyze the user's LinkedIn profile thoroughly by visiting the provided URL and examining the details such as their headline, experience, skills, and other visible information. Use this analysis to craft the roast. Keep it concise, witty, and free of hashtags."],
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

#Uncomment below lines only while running the app.py on local environment for testing. For production deployment comment it out as we are using AWS Lambda as a compute environment.

# if __name__ == "__main__":
#     app.run(debug=True, port=5000)

