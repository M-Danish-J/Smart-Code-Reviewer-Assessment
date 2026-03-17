# Smart Code Reviewer 🤖

A premium Streamlit application that provides automated code reviews using OpenAI's GPT-4o model.

## Features

- **Modern UI**: Dark-themed, responsive design with a professional aesthetic.
- **Deep Analysis**: Reviews code for Readability, Structure, and Maintainability.
- **Actionable Feedback**: Provides exactly three improvements and one positive note.
- **Customizable**: Allows selecting different GPT models and adjusting the feedback focus.

## Setup Instructions

1. **Install Dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**:

   ```bash
   streamlit run app.py
   ```

3. **Configure API Key**:
   Enter your OpenAI API key in the sidebar of the application to start reviewing code.

## How it Works

The application uses a specific system prompt to guide the AI in providing constructive, senior-level code reviews. It evaluates the pasted code snippet and returns a structured markdown response highlight key insights.
