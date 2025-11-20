# AI Interview Exam — LLM-Powered Conversational MCQ

A conversational exam system built with **Python + Flask** and powered by **Ollama** (free, open-source LLM). The LLM acts as an intelligent interviewer that:
- Asks open-ended questions about AI implementation
- Listens and follows up naturally
- Evaluates answers based on understanding (not keyword matching)
- Decides when to pass/fail and move to the next question
- Maintains full context throughout the conversation

**No API keys needed! Everything runs locally for free.**

## Setup

### Prerequisites
- Python 3.8+ installed
- Ollama installed (https://ollama.ai) - FREE download

### Installation

1. **Download and install Ollama** from https://ollama.ai

2. **Start Ollama** in a terminal:
   ```bash
   ollama serve
   ```

3. **Download a model** in a new terminal:
   ```bash
   ollama pull mistral
   ```
   (First time only, ~5GB download)

4. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Create `.env` file** (copy from `.env.example`):
   ```bash
   copy .env.example .env
   ```

### Running

```bash
python app.py
```

Then open your browser to **http://localhost:5000**

## How It Works

1. **Start Exam** → LLM introduces Question 1
2. **Chat Naturally** → Type your answer; LLM follows up
3. **Pass or Fail** → After 2–3 exchanges, LLM evaluates and either:
   - ✅ **PASS** → Move to next question
   - ❌ **FAIL** → Restart from Question 1
4. **Complete** → After 4 passed questions, see your score

## Features

- **"Help"** button → Get hints for the current question
- **"Am I stuck?"** button → Encouragement and guidance
- **"Restart"** button → Reset the exam from the beginning
- **Progress bar** → Visual progress tracking
- **Conversational** → Answer naturally, not multiple-choice

## Question Topics

1. **Is AI useful for companies?** - Discuss business value, automation, ROI, risks
2. **If you were a manager, how would you implement AI?** - Strategy, pilots, team, measurement
3. **What's the first thing before deploying an AI system?** - Prerequisites, requirements, metrics
4. **Which is important for responsible AI?** - Transparency, monitoring, fairness, ethics

## Customization

### Add/Modify Questions
Edit `app.py` and update the `QUESTIONS` list:
```python
{
    'id': 5,
    'title': 'Your new question?',
    'context': 'Context and hints for the LLM interviewer...'
}
```

### Change Model
In `app.py`, find the `openai.ChatCompletion.create()` call and change:
```python
model='gpt-3.5-turbo',  # Change to 'gpt-4', etc.
```

### Adjust Difficulty
Modify the `get_system_prompt()` function in `app.py` to be stricter or more lenient in evaluation criteria.

## Troubleshooting

- **"Cannot connect to Ollama at http://localhost:11434"** → Make sure Ollama is running with `ollama serve`
- **"ModuleNotFoundError: No module named 'flask'"** → Run `pip install -r requirements.txt`
- **Model download stuck** → Check your internet. Mistral is ~5GB
- **Slow responses** → Normal! Local LLMs take 10-30 seconds. That's the tradeoff for being free!

## Production Notes

- Replace in-memory session storage with a database (Redis, PostgreSQL, etc.)
- Add rate limiting for API calls
- Implement proper logging and error tracking
- Add authentication if deployed publicly
- Use `gunicorn` for production deployment instead of Flask's dev server
