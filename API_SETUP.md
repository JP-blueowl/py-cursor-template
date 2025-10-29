# How to Set Up OpenAI API

## Step 1: Get an API Key
1. Go to https://platform.openai.com/api-keys
2. Sign up or log in to your OpenAI account
3. Click "Create new secret key"
4. Copy the key (it looks like: sk-...)

## Step 2: Set Your API Key
Choose one of these methods:

### Method A: Environment Variable (Recommended)
- Windows: Open Command Prompt and type:
  ```
  set OPENAI_API_KEY=your_key_here
  ```
- Mac/Linux: Open Terminal and type:
  ```
  export OPENAI_API_KEY=your_key_here
  ```

### Method B: Direct in Code (Not Recommended for Real Projects)
Replace `os.getenv("OPENAI_API_KEY")` with your actual key in quotes:
```python
openai.api_key = "sk-your_actual_key_here"
```

## Step 3: Install Dependencies
Run this command in your terminal:
```
install-req
```

## Step 4: Run the Program
```
python openai_example.py
```

## What the Program Does
The program asks OpenAI to write a paragraph about vibecoding, then:
1. Shows the text on screen
2. Saves it to a file called 'vibecoding_description.txt'

## Troubleshooting
- If you get an error about the API key, make sure you set it correctly
- If you get an error about the openai library, run `install-req` again
- Make sure you have internet connection
