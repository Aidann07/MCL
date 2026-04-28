from django.contrib import admin
from .models import ChatMessage


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('sender', 'user', 'message', 'timestamp')
    list_filter = ('sender',)
    search_fields = ('message', 'user__username')
    readonly_fields = ('timestamp',)
