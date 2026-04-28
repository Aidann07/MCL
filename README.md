# MCL v2 with AI Chatbot

This version includes a floating AI chatbot widget fixed to the bottom-right corner on all pages.

## Run

```bash
pip install django pillow
python manage.py migrate
python manage.py seed_products
python manage.py runserver
```

Then open:

```bash
http://127.0.0.1:8000
```

## AI setup

The project loads `.env` automatically.

Required values:

```env
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-4.1-mini
```

If OpenAI is unavailable, the chatbot can use Groq. If both are unavailable, it falls back to the built-in store assistant.

## What changed

- Real AI chatbot provider support via OpenAI or Groq API
- Floating chat button on all pages
- Chat removed from the header/menu row
- Improved popup layout and typing state
- Conversation history stored in the database
