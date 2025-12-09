# app/models.py
from datetime import datetime
from typing import List, Optional
from sqlmodel import SQLModel, Field
from pydantic import BaseModel

class Reminder(SQLModel, table=True):
    # Database table model
    id: Optional[int] = Field(default=None, primary_key=True)
    date: str
    time: str
    description: str
    created_at: datetime = Field(default_factory=datetime.now)

class ReminderBase(BaseModel):
    # Base Pydantic model for reminders (used by AI)
    date: str
    time: str
    description: str

class ReminderList(BaseModel):
    # AI response format
    reminders: List[ReminderBase]  # ← Use ReminderBase, not Reminder

class ReminderRequest(BaseModel):
    # User request format
    text: str

class ReminderResponse(BaseModel):
    # API response format
    id: int
    date: str
    time: str
    description: str
    created_at: datetime
