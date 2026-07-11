# API Keys & Google Credentials Setup Guide

This guide provides step-by-step instructions to obtain all the API keys and Google credentials needed to run the AI Voice Assistant.

---

## 1. Deepgram API Key (STT & TTS)
Deepgram is used for real-time speech-to-text (STT) transcription and text-to-speech (TTS) voice generation.

1. Go to the [Deepgram Console](https://console.deepgram.com/).
2. Sign up with your email or GitHub account.
3. Once logged in, click on **API Keys** in the left sidebar menu.
4. Click **Create a New API Key**.
5. Give the key a description (e.g., `AI Voice Assistant Key`).
6. Select the **Administrator** role (or standard Member permissions).
7. Click **Create Key**.
8. **Copy the generated key immediately** and save it safely. (It will not be shown again!)

---

## 2. Tavily API Key (Web Search)
Tavily is used by the assistant to search the web for up-to-date information.

1. Go to the [Tavily Dashboard](https://tavily.com/).
2. Sign up or log in.
3. On the dashboard home page, you will see your **API Key** listed under the default project.
4. Click the copy icon to copy your key.

---

## 3. Groq API Key (Llama 3 LLM)
Groq is used to power the fast conversational reasoning using Llama3.

1. Go to the [Groq Console](https://console.groq.com/).
2. Sign up or log in.
3. Click on **API Keys** in the left navigation sidebar.
4. Click **Create API Key**.
5. Name it (e.g., `Voice Assistant Key`) and click **Submit**.
6. Copy the API key and store it somewhere safe.

---

## 4. Google Gemini API Key (Embeddings)
Google Gemini is used for embedding document chunks in the Knowledge Base vector database.

1. Go to [Google AI Studio](https://aistudio.google.com/).
2. Log in using your Google Account.
3. Click the **Get API key** button in the top left or top navigation.
4. Click **Create API key**.
5. Select a Google Cloud project (or create a new one automatically) and click **Create API key in existing project**.
6. Copy the API key.

---

## 5. Google OAuth 2.0 Credentials (Calendar & Contacts)
To allow the assistant to manage your Google Calendar and Contacts, you need a `credentials.json` file.

1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Log in and create a new project (click the project dropdown in the top-left -> **New Project**). Name it (e.g., `AI Voice Assistant`).
3. Enable the APIs:
   - Search for **Google Calendar API** and click **Enable**.
   - Search for **Google People API** (for Contacts) and click **Enable**.
4. Set up the **OAuth Consent Screen**:
   - In the left menu, go to **APIs & Services** > **OAuth consent screen**.
   - Choose **User Type**: **External** and click **Create**.
   - Fill in the required fields:
     - *App name*: `AI Voice Assistant`
     - *User support email*: Your Gmail address.
     - *Developer contact information*: Your Gmail address.
   - Click **Save and Continue**.
   - On the **Scopes** page, click **Add or Remove Scopes**. Add the following scopes:
     - `.../auth/calendar.events` (Manage your calendar events)
     - `.../auth/contacts` (Manage your contacts)
     - `.../auth/contacts.readonly` (View your contacts)
   - Click **Save and Continue**.
   - On the **Test Users** page, click **+ Add Users** and type your own Gmail address. This is critical so you can log in during development.
   - Click **Save and Continue** and finish the setup.
5. Create OAuth Credentials:
   - Go to **APIs & Services** > **Credentials** from the left menu.
   - Click **+ Create Credentials** at the top and select **OAuth client ID**.
   - Select **Application type**: **Desktop app**.
   - Name it (e.g., `Voice Assistant Client`) and click **Create**.
   - You will see a confirmation dialog. Click the **Download JSON** button to download the file.
6. Rename the downloaded file to exactly `credentials.json` and move it into the project root directory (`c:\Users\VSB_AIDS_C112\Desktop\AI-Voice-assistant-main\AI-Voice-assistant-main\credentials.json`).

---

## 6. Gmail App Password (Emailing Tool)
The assistant uses Gmail SMTP to send emails. Due to modern security rules, you cannot use your regular Gmail password. You must generate an **App Password**.

1. Go to your [Google Account Settings](https://myaccount.google.com/).
2. Go to the **Security** tab on the left.
3. Make sure **2-Step Verification** is turned **ON** under "How you sign in to Google". If it is not, enable it first.
4. Search for "App passwords" in the top search bar, or go to [Google App Passwords](https://myaccount.google.com/apppasswords) directly.
5. Enter a name for the app (e.g., `AI Voice Assistant`) and click **Create**.
6. A popup will show a 16-character passcode (e.g., `abcd efgh ijkl mnop`). **Copy this password** (ignore the spaces; enter it without spaces as `GMAIL_APP_PASSWORD` in your `.env` file).
7. Save your Gmail email address as `GMAIL_MAIL`.
