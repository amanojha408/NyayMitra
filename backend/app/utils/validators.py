"""Utility Functions"""

import logging
import uuid
from datetime import datetime
from typing import Optional

logger = logging.getLogger(__name__)


def generate_uuid() -> str:
    """Generate a UUID"""
    return str(uuid.uuid4())


def get_timestamp() -> str:
    """Get current timestamp"""
    return datetime.now().isoformat()


def format_text(text: str, language: str = "en") -> str:
    """Format text for output"""
    return text.strip()


def validate_phone(phone: str) -> bool:
    """Validate Indian phone number"""
    phone = phone.replace("+91", "").replace("-", "").replace(" ", "")
    return len(phone) == 10 and phone.isdigit()


def validate_state(state: str) -> bool:
    """Validate Indian state"""
    valid_states = [
        "Maharashtra", "Delhi", "Tamil Nadu", "Karnataka",
        "Telangana", "Gujarat", "Rajasthan", "West Bengal",
        "Uttar Pradesh", "Madhya Pradesh", "Punjab", "Kerala",
        "Haryana", "Bihar", "Jharkhand", "Chhattisgarh",
        "Assam", "Odisha", "Goa", "Himachal Pradesh",
        "Uttarakhand", "Jammu and Kashmir", "Ladakh"
    ]
    return state in valid_states


class RateLimiter:
    """Simple rate limiter"""
    def __init__(self, max_calls: int, time_window: int):
        self.max_calls = max_calls
        self.time_window = time_window
        self.calls = {}
    
    def is_allowed(self, identifier: str) -> bool:
        """Check if request is allowed"""
        now = datetime.now().timestamp()
        if identifier not in self.calls:
            self.calls[identifier] = []
        
        # Remove old calls
        self.calls[identifier] = [
            call_time for call_time in self.calls[identifier]
            if now - call_time < self.time_window
        ]
        
        if len(self.calls[identifier]) < self.max_calls:
            self.calls[identifier].append(now)
            return True
        return False
