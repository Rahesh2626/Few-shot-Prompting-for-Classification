import os
from google import genai
from google.genai import types
import config
client = genai.Client(api_key = config.GEMINI_API_KEY)
def generate_response(prompt, temperature = 0.3):
    try:
        contents = [types.Content(role = "user", parts = [types.Part.from_text(text = prompt)])]
        config_params = types.GenerateContentConfig(temperature = temperature)
        response = client.models.generate_content(model = "gemini-2.0-flash", contents = contents, config = config_params)
        return response.text
    except Exception as e:
        return f"Error{str(e)}"
def rl():
    print("Reinforceent Learning Activity")
    prompt = input("Enter a prompt for AI Model")
    initial_response = generate_response(prompt)
    print(f"initial Ai response {initial_response}")
    rating = int(input("Rate the Response 1-5:"))
    feedback = input("Provide feedback for the Improvement")
    improved_response = f"{initial_response}(improved with your feedback{feedback})"
    print(f"improved ai response{improved_response}")
    print("reflection")
    print("1.How did the models response improved with AI")
    print("2. How does the reinforcement learning helped ai to improve it performence")
def rb():
    print("role based prompt activity")
    category = input("Enter a Category science, history, maths")
    item = input(f"Enter a specific {category} topic(xample Photosynthesis for science)")
    teacher_prompt =  f"you are a teacher explain {item} in simple terms"
    expert_prompt =  f"you are a expert in {category} explain {item} in detailed terms"
    teacher_response = generate_response(teacher_prompt)
    expert_response = generate_response(expert_prompt)
    print(f"teachers perspective --- {teacher_response}")
    print(f"experts perspective --- {expert_response}")
    print("reflection")    
    print("1. How did AI response differ between teacher and expert")
    print("2. How can role based prompt help tailor ai response")
def run_activity():
    print("Ai learning activity ")
    activity_choice = input("Which activity would you like to run 1. Reinforcement Learining 2. Role Based Prompt")
    if activity_choice == "1":
        rl()
    elif activity_choice == "2":
        rb()
    else:
        print("Invalid Choice")
if __name__ == "__main__":
    run_activity()