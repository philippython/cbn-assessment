import os
import google.generativeai as genai

def ask_gemini(question: str, model_name: str = "gemini-2.5-flash") -> str:
    # Make sure your environment variable is set: export GEMINI_API_KEY="YOUR_KEY"
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise EnvironmentError("Please set the GEMINI_API_KEY environment variable.")

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(model_name)

    response = model.generate_content(question)
    return response.text

if __name__ == "__main__":
    question = "Who is Donald Trump?"
    try:
        answer = ask_gemini(question)
        print("Question:", question)
        print("Gemini's answer:", answer)
    except Exception as e:
        print("Error calling Gemini API:", e)
