import asyncio
import os
import json
from dataclasses import dataclass
from typing import Optional
from openai import AsyncOpenAI
from dotenv import load_dotenv

load_dotenv()


# Dataclass
@dataclass
class MessageResponse:
    response_text: str
    confidence: float
    suggested_action: str
    channel_formatted_response: str
    error: Optional[str]


# Empty input handler
def _empty_response():
    return MessageResponse("", 0.0, "", "", "Empty input")


# System prompt
SYSTEM_PROMPT = """
You are a telecom support agent.

Understand the user's problem and respond clearly.
Also suggest what they should do next.

Return ONLY JSON like:
{
  "response_text": "...",
  "confidence": 0.8,
  "suggested_action": "..."
}
"""
async def mock_ai_response(message: str):
    message = message.lower()

    if "internet" in message or "network" in message:
        return {
            "response_text": "It seems like a network issue. Please restart your router and check again.",
            "confidence": 0.85,
            "suggested_action": "Restart router"
        }

    elif "bill" in message or "payment" in message:
        return {
            "response_text": "You can check your billing details in the app or clear any pending dues.",
            "confidence": 0.9,
            "suggested_action": "Check billing section"
        }

    elif "cancel" in message:
        return {
            "response_text": "I understand you want to cancel. I will connect you to an agent for assistance.",
            "confidence": 0.95,
            "suggested_action": "Escalate to human agent"
        }

    else:
        return {
            "response_text": "I'm here to help. Could you please provide more details?",
            "confidence": 0.6,
            "suggested_action": "Ask for clarification"
        }


# Main function
async def handle_message(customer_message: str, customer_id: str, channel: str):
    
    if not customer_message.strip():
        return _empty_response()

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": customer_message}
    ]

    try:
         
        data = await mock_ai_response(customer_message)
        text = data.get("response_text", "")
        confidence = data.get("confidence", 0.5)
        action = data.get("suggested_action", "")

        # format by channel
        if channel == "voice":
            formatted = text[:100]
        elif channel == "whatsapp":
            formatted = "📱 " + text
        else:
            formatted = text

        return MessageResponse(text, confidence, action, formatted, None)

    except Exception as e:
        return MessageResponse("", 0.0, "", "", str(e))