# Project 1: AI Chatbot

A beginner-friendly chatbot built with **Python**, **Streamlit**, and the **OpenAI API**.

This guide is written for Windows PowerShell, with macOS/Linux alternatives where useful.

## 1. What you need

- Python 3.11 or newer
- Visual Studio Code (recommended)
- An OpenAI API key
- An internet connection

> **Important:** ChatGPT subscriptions and OpenAI API billing are separate. API use may require billing or available API credits.

## 2. Open the project folder

Extract the downloaded ZIP file. In VS Code, open the `ai_engineer_5_projects` folder.

Open **Terminal → New Terminal**, then run:

```powershell
cd 01_ai_chatbot
```

## 3. Create a virtual environment

```powershell
python -m venv .venv
```

## 4. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\\Scripts\\Activate.ps1
```

Windows Command Prompt:

```bat
.venv\\Scripts\\activate.bat
```

macOS/Linux:

```bash
source .venv/bin/activate
```

When activation works, `(.venv)` appears at the start of your terminal prompt.

### If PowerShell blocks activation

Run this in the current PowerShell window:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate again:

```powershell
.venv\\Scripts\\Activate.ps1
```

## 5. Install the required packages

With `(.venv)` active, run:

```powershell
python -m pip install -r requirements.txt
```

Wait for the installation to finish. A successful installation ends with a `Successfully installed ...` message.

## 6. Create an OpenAI API key

1. Sign in at https://platform.openai.com/
2. Open https://platform.openai.com/api-keys
3. Create a new secret key and copy it.
4. Keep the key private. Never send it in chat, screenshots, email, or GitHub.

If a key has been exposed, revoke it and create a replacement.

> API access is billed separately from ChatGPT. You may need to set up API billing or have available API credits.

## 7. Create the `.env` file

Inside `01_ai_chatbot`, create a file named exactly `.env` (not `.env.txt`).

Add these lines, replacing the placeholder with your own secret key:

```env
OPENAI_API_KEY=your_secret_key_here
OPENAI_MODEL=gpt-4.1-mini
```

Do not add quotation marks or spaces around the `=` sign. Save the file.

## 8. Protect your API key

Create a file named `.gitignore` inside `01_ai_chatbot` and add:

```gitignore
.env
.venv/
__pycache__/
```

Never upload `.env` to GitHub.

## 9. Run the chatbot

In the terminal, still inside `01_ai_chatbot` with `(.venv)` active, run:

```powershell
streamlit run app.py
```

Streamlit should display a local address similar to:

```text
Local URL: http://localhost:8501
```

Open that address in your browser. Keep the terminal open while using the chatbot.

Try asking:

```text
Explain Python variables to me like I am a beginner.
```

## 10. Stop and restart the chatbot

To stop the app, click its terminal and press `Ctrl + C`.

To run it again later, open a terminal in `01_ai_chatbot`, activate the environment if needed, then run:

```powershell
.venv\\Scripts\\Activate.ps1
streamlit run app.py
```

## 11. Common problems

### `Add OPENAI_API_KEY to a .env file`

- Check that `.env` is in `01_ai_chatbot`, next to `app.py`.
- Check that its name is `.env`, not `.env.txt`.
- Check that the first line starts with `OPENAI_API_KEY=`.
- Save the file and restart Streamlit.

### Invalid API key / authentication error

- Check that the key is complete and current.
- Remove accidental spaces or quotation marks.
- Revoke any key that was exposed and create a new one.
- Do not paste the secret key into a support chat.

### `insufficient_quota` or billing error

Your API account may not have available credit or billing enabled. Check:
https://platform.openai.com/settings/organization/billing

### `streamlit` is not recognized

Activate `.venv`, then run:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

### Browser page does not open

Find `Local URL` in the terminal and open it manually:

```text
http://localhost:8501
```

Do not close the terminal while the app is running.

## 12. Understand the code

- `st.chat_input()` receives the user's message.
- `st.session_state` stores conversation history during the session.
- `OpenAI()` creates the API client using the key loaded from `.env`.
- `client.responses.create()` sends the conversation to the model.
- `response.output_text` contains the model's text response.
- `st.chat_message()` displays the messages.

## 13. Beginner challenge

1. Add a button to clear the conversation.
2. Change the system instruction so the assistant acts as a patient Python tutor.
3. Display a helpful message if the API request fails.
4. Add a project description and screenshots to your GitHub repository.

## Setup checklist

- [ ] Python is installed.
- [ ] Project folder is open in VS Code.
- [ ] Virtual environment is created and activated.
- [ ] Requirements are installed.
- [ ] `.env` contains a valid API key.
- [ ] `.env` is listed in `.gitignore`.
- [ ] `streamlit run app.py` starts the application.
- [ ] The chatbot answers a test question.
