# Prompt Engineering Practice Scripts

A collection of small Python scripts built while learning prompt engineering fundamentals from DeepLearning.AI's **"ChatGPT Prompt Engineering for Developers"** course. Each script demonstrates a different practical use case for LLM APIs.

## 🎯 Purpose

This repo documents hands-on practice with:
- Designing effective system and user prompts
- Using the OpenAI API for real-world text tasks
- Understanding how prompt structure affects model output

## 📂 Scripts

### 1. `summarizer.py`
Takes a block of text and returns a concise 3-bullet-point summary.

**Example use case:** Condensing news articles, reports, or long emails into quick takeaways.

```bash
python summarizer.py
```

### 2. `qa_bot.py`
A simple question-answering script that answers questions **only** based on a given context — and says "I don't know" if the answer isn't in the provided text (reduces hallucination).

**Example use case:** Building a mini FAQ bot or document-based assistant.

```bash
python qa_bot.py
```

### 3. `tone_changer.py`
Rewrites a given piece of text in a specified tone (e.g., formal, casual, professional) while preserving the original meaning.

**Example use case:** Adjusting the tone of emails or messages before sending.

```bash
python tone_changer.py
```

## 🛠️ Setup

1. Clone this repo
2. Install dependencies:
   ```bash
   pip install openai python-dotenv
   ```
3. Create a `.env` file in the root folder with your API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```
4. Run any script:
   ```bash
   python <script_name>.py
   ```

## 🧠 What I Learned

- How changing the **system message** significantly shapes model behavior
- The difference between vague vs. specific prompts, and how that affects output quality
- How to structure prompts for summarization, Q&A, and text transformation tasks
- Basics of working with the OpenAI Chat Completions API

## 📚 Reference

Based on concepts from [DeepLearning.AI's Prompt Engineering for Developers](https://www.deeplearning.ai/short-courses/chatgpt-prompt-engineering-for-developers/) course.

---

*Part of a self-study plan to build practical AI + software development skills.*
