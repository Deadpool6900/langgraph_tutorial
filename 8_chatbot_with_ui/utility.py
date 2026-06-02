from enum import Enum
from typing import TypedDict
import uuid 

def generate_thread_id(): 
    return uuid.uuid4()

class AvailableRoles(Enum):
    USER = "user"
    AI = "ai"


class ChatSchema(TypedDict):
    role: AvailableRoles
    content: str