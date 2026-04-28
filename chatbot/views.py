import json
import logging
import os

import requests as http_requests

from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST

from .models import ChatMessage

logger = logging.getLogger(__name__)

SUGGESTIONS = [
    "Tell me about MCL",
    "Show women's products",
    "Show men's products",
    "Delivery information",
    "How do returns work?",
    "Help me choose a size",
    "Tell me about MCL",
    "Shipping info",
]

MCL_SYSTEM_PROMPT = """You are MCL Assistant — a smart, friendly AI assistant embedded in the MCL (Mongolian Luxury Couture) online store.

You have two roles:
1. Store assistant — help users with MCL-related topics: products, catalog, styling advice, sizing, materials, prices, shipping, returns, payment, account, and orders.
2. General AI assistant — answer ANY question the user asks, just like a knowledgeable helpful assistant would. This includes general knowledge, science, math, coding, writing, translation, advice, and more.

Rules:
- Always reply in the same language as the user's latest message (Kazakh, Russian, English — whichever the user uses).
- Be natural, warm, and conversational — never robotic.
- For MCL topics, be specific and practical.
- For general questions, give clear, accurate, and helpful answers.
- Never refuse to answer a reasonable question by saying "I only answer store-related questions."
- Keep answers concise but complete. Use bullet points or lists when it helps clarity.
- If you are unsure about something, say so honestly.
"""


def _conversation_queryset(request):
    if request.user.is_authenticated:
        return ChatMessage.objects.filter(user=request.user)
    if not request.session.session_key:
        request.session.create()
    return ChatMessage.objects.filter(session_key=request.session.session_key or "")


def _call_groq_api(conversation_history):
    api_key = getattr(settings, "GROQ_API_KEY", os.environ.get("GROQ_API_KEY", ""))
    if not api_key:
        raise RuntimeError("Missing GROQ_API_KEY")

    response = http_requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json={
            "model": "llama-3.3-70b-versatile",
            "max_tokens": 1024,
            "temperature": 0.7,
            "messages": [{"role": "system", "content": MCL_SYSTEM_PROMPT}] + conversation_history,
        },
        timeout=30,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"].strip()


def _fallback_response(conversation_history, user=None):
    from .bot import get_bot_response
    last_user_msg = next((m["content"] for m in reversed(conversation_history) if m["role"] == "user"), "")
    return get_bot_response(last_user_msg, conversation_history=conversation_history, user=user)


def _get_ai_response(conversation_history, user=None):
    try:
        return _call_groq_api(conversation_history)
    except Exception as e:
        logger.error("Groq API error: %s", e)
    return _fallback_response(conversation_history, user=user)


def chatbot_view(request):
    history = list(_conversation_queryset(request).order_by("-timestamp")[:50])
    history.reverse()
    return render(request, "chatbot/chatbot.html", {
        "history": history,
        "suggestions": SUGGESTIONS,
    })


@require_GET
def chat_history_api(request):
    history = list(_conversation_queryset(request).order_by("-timestamp")[:20])
    history.reverse()
    return JsonResponse({
        "history": [
            {
                "sender": msg.sender,
                "message": msg.message,
                "time": msg.timestamp.strftime("%H:%M"),
            }
            for msg in history
        ]
    })


@require_POST
def chat_api(request):
    try:
        data = json.loads(request.body)
        user_message = data.get("message", "").strip()
    except (json.JSONDecodeError, KeyError):
        return JsonResponse({"error": "Invalid request"}, status=400)

    if not user_message:
        return JsonResponse({"error": "Empty message"}, status=400)

    if not request.session.session_key:
        request.session.create()
    session_key = request.session.session_key or ""
    user_obj = request.user if request.user.is_authenticated else None

    prev_msgs = list(_conversation_queryset(request).order_by("-timestamp")[:20])
    prev_msgs.reverse()

    conversation_history = []
    for msg in prev_msgs:
        role = "user" if msg.sender == "user" else "assistant"
        conversation_history.append({"role": role, "content": msg.message})
    conversation_history.append({"role": "user", "content": user_message})

    bot_reply = _get_ai_response(conversation_history, user=user_obj)

    ChatMessage.objects.create(user=user_obj, session_key=session_key, sender="user", message=user_message)
    ChatMessage.objects.create(user=user_obj, session_key=session_key, sender="bot", message=bot_reply)

    return JsonResponse({"reply": bot_reply})


@require_POST
def transcribe_audio(request):
    api_key = getattr(settings, "GROQ_API_KEY", os.environ.get("GROQ_API_KEY", ""))
    if not api_key:
        return JsonResponse({"error": "Missing GROQ_API_KEY"}, status=500)

    audio_file = request.FILES.get("audio")
    if not audio_file:
        return JsonResponse({"error": "No audio file"}, status=400)

    try:
        response = http_requests.post(
            "https://api.groq.com/openai/v1/audio/transcriptions",
            headers={"Authorization": f"Bearer {api_key}"},
            files={"file": (audio_file.name or "audio.webm", audio_file.read(), audio_file.content_type or "audio/webm")},
            data={"model": "whisper-large-v3-turbo", "response_format": "json"},
            timeout=30,
        )
        response.raise_for_status()
        text = response.json().get("text", "").strip()
        return JsonResponse({"text": text})
    except Exception as e:
        logger.error("Whisper error: %s", e)
        return JsonResponse({"error": str(e)}, status=500)


@require_POST
def clear_chat(request):
    _conversation_queryset(request).delete()
    return JsonResponse({"status": "cleared"})