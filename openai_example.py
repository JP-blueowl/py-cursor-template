import openai
import os

# Set up your OpenAI API key
# You need to get this from https://platform.openai.com/api-keys
openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_vibecoding_text():
    """
    This function asks OpenAI to generate text about vibecoding.
    It's like asking a smart friend to write about a topic for you.
    """
    try:
        # Ask OpenAI to generate text about vibecoding
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": "Write a short paragraph about vibecoding - what it is and why it's useful for learning programming."}
            ],
            max_tokens=200  # Limit the response to about 200 words
        )
        
        # Get the generated text
        generated_text = response.choices[0].message.content
        
        # Show the result
        print("Generated text about vibecoding:")
        print("-" * 40)
        print(generated_text)
        
        # Save it to a file
        with open('vibecoding_description.txt', 'w') as f:
            f.write(generated_text)
        
        print("\nText saved to 'vibecoding_description.txt'")
        
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure you have set your OPENAI_API_KEY environment variable")

# Run the function
if __name__ == "__main__":
    generate_vibecoding_text()
