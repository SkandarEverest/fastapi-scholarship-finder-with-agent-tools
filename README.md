# Scholarship Finder Agent (Assignment 5)

A streaming AI chatbot built with **FastAPI** and the **OpenAI Agents
SDK** that helps users discover scholarships matching their preferences.

This project demonstrates how to build an **AI-enabled web backend**
with tool usage, streaming responses, and session memory.

------------------------------------------------------------------------

# Features

-   FastAPI backend
-   Streaming AI responses
-   Tool-based AI agent
-   Scholarship search using DuckDuckGo (DDGS)
-   Web page extraction using Crawl4AI
-   Scholarship match scoring
-   Application checklist generator
-   Session memory using SQLite
-   Simple chat UI

------------------------------------------------------------------------

# Architecture

User (Chat UI) ↓ FastAPI `/chat/stream` ↓ AI Agent (OpenAI Agents SDK) ↓
Tools

-   `search_scholarship_links()`
-   `extract_scholarship_details()`
-   `score_scholarship_match()`
-   `generate_application_checklist()`

------------------------------------------------------------------------

# Project Structure

    assignment-5-scholarship-agent/
    │
    ├── app/
    │   ├── main.py
    │   ├── agent.py
    │   ├── llm.py
    │   ├── tools.py
    │   ├── schemas.py
    │   ├── chat.html
    │   └── routes/
    │       └── chat.py
    │
    ├── .env
    ├── .gitignore
    ├── pyproject.toml
    ├── uv.lock
    └── README.md

------------------------------------------------------------------------

# Setup

Clone the repository and install dependencies using **uv**.

    uv sync

Create a `.env` file:

    OPENROUTER_API_KEY=your_api_key_here

------------------------------------------------------------------------

# Run the Application

Start the server:

    uv run uvicorn app.main:app --reload

Open the chat interface:

    http://localhost:8000

------------------------------------------------------------------------

# Example Chat Prompts

Try these messages to showcase different tools:

Search scholarships:

    Find master's scholarships in France for artificial intelligence

Inspect scholarship details:

    Can you check the details of the Eiffel Excellence Scholarship?

Compare scholarship fit:

    Which scholarship fits me best if I am from Indonesia and want a fully funded master's in AI?

Generate application checklist:

    What should I prepare for the Eiffel Excellence Scholarship?

------------------------------------------------------------------------

# What I Learned From This Assignment

### 1. Building an AI-powered backend

I learned how to integrate an **AI agent into a FastAPI application**
instead of calling a model directly.

### 2. Tool-based AI architecture

Instead of giving the model all responsibilities, we let the AI **call
external tools** to perform tasks like:

-   searching scholarships
-   extracting web page information
-   scoring match quality
-   generating checklists

### 3. Streaming responses

Using `Runner.run_streamed()` and FastAPI streaming responses allows the
UI to display the AI answer **token-by-token**, similar to ChatGPT.

### 4. Session memory

Using `SQLAlchemySession` allows the chatbot to remember previous
messages during a conversation.

### 5. AI agent control

I learned how to: - design system prompts - prevent tool loops - limit
agent turns - structure tool outputs for better reasoning

### 6. AI-enabled product design

This assignment demonstrated how to turn LLMs into **real
applications**, not just simple prompts.

------------------------------------------------------------------------

# Technologies Used

-   FastAPI
-   OpenAI Agents SDK
-   LiteLLM
-   OpenRouter
-   Crawl4AI
-   DDGS
-   SQLite
-   HTML + JavaScript

------------------------------------------------------------------------

# Author

Created for the **AI-Enabled Python Web Development Program**.
