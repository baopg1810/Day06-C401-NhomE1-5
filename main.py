import os
import json
import google.generativeai as genai
from prompts import build_prompt

def analyze_symptoms(symptoms, model_name, history=[], db_data=None):
    """
    Calls the Gemini API using the official Google GenAI SDK.
    Configures the API key, constructs the prompt, executes the generation,
    and returns a parsed dictionary containing the recommendations.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Chưa tìm thấy GEMINI_API_KEY trong biến môi trường.")
    
    # Load db_data if not provided
    if db_data is None:
        db_path = os.path.join(os.path.dirname(__file__), "chatbot_database.json")
        with open(db_path, "r", encoding="utf-8") as f:
            db_data = json.load(f)

    # Configure API
    genai.configure(api_key=api_key)
    
    # Set model configuration for structured JSON output
    generation_config = {
        "temperature": 0.1,
        "top_p": 0.95,
        "max_output_tokens": 1024,
        "response_mime_type": "application/json",
    }
    
    # Instantiate model
    model = genai.GenerativeModel(model_name=model_name)
    
    # Build prompt including history context and database data
    prompt = build_prompt(symptoms, db_data, history)
    
    # Generate content
    response = model.generate_content(
        prompt,
        generation_config=generation_config
    )
    
    # Parse and return JSON
    response_text = response.text.strip()
    
    # Clean markdown code blocks if present
    if response_text.startswith("```json"):
        response_text = response_text[7:]
    elif response_text.startswith("```"):
        response_text = response_text[3:]
    if response_text.endswith("```"):
        response_text = response_text[:-3]
    response_text = response_text.strip()

    # Extract JSON content within outermost braces
    start_idx = response_text.find("{")
    end_idx = response_text.rfind("}")
    if start_idx != -1 and end_idx != -1:
        response_text = response_text[start_idx:end_idx+1]

    try:
        return json.loads(response_text)
    except json.JSONDecodeError as e:
        print("--- JSON DECODE ERROR RAW RESPONSE ---")
        print(response.text)
        print("--------------------------------------")
        raise e



