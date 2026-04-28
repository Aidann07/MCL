from django.db import models
from accounts.models import CustomUser


class ChatMessage(models.Model):
    """Store every chatbot conversation message in DB"""
    SENDER_CHOICES = [('user', 'User'), ('bot', 'Bot')]

    user = models.ForeignKey(
        CustomUser, on_delete=models.SET_NULL,
        null=True, blank=True, related_name='chat_messages'
    )
    session_key = models.CharField(max_length=40, blank=True, default='')
    sender = models.CharField(max_length=10, choices=SENDER_CHOICES)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['timestamp']
        verbose_name = 'Chat Message'

    def __str__(self):
        return f'[{self.sender}] {self.message[:50]}'
