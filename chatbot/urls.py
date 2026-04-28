from django.urls import path
from . import views

urlpatterns = [
    path('', views.chatbot_view, name='chatbot'),
    path('api/', views.chat_api, name='chat_api'),
    path('history/', views.chat_history_api, name='chat_history_api'),
    path('clear/', views.clear_chat, name='clear_chat'),
    path('transcribe/', views.transcribe_audio, name='transcribe_audio'),
]