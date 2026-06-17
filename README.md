# AI Study Buddy 🧠📝

A full-stack, AI-powered multi-page web application designed to help students optimize their learning workflow. The system features a centralized secure login portal, automated quiz generation modules, and deep contextual notes summarization pipelines.

## 🚀 Key Features

* **Multi-Page Interface:** Smooth page routing built natively via Streamlit.
* **User Authentication:** Secure local login management layer linked to a relational database.
* **AI Quiz Generator:** Dynamic question mapping database engines for student self-assessment.
* **Notes Summarizer:** High-performance PDF parser paired with core LLM prompt pipelines to generate instant, clean review sheets.

## 🗂️ Architectural Breakdown

* `app.py` - Main landing page and system initialization script.
* `/pages` - Frontend multi-page interface views (Login, Quiz Generator, Summarizer).
* `/models` - Backend core logic containing LLM and generation pipeline integrations.
* `/database` - Relational storage tier managing user credentials and session history.
* `/utils` - File processing utility modules (PDF textual analysis extraction).

## 🛠️ Local Setup Guide

1. Clone this repository to your local machine.
2. Initialize and activate your virtual environment:
   ```bash
   source venv/bin/activate