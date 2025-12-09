# app/routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from typing import List

from .database import get_session
from .models import Reminder, ReminderRequest, ReminderResponse
from .services import process_text_with_ai

router = APIRouter()

@router.post("/reminders/", response_model=dict)
def create_reminder(request: ReminderRequest, session: Session = Depends(get_session)):
    """
    Create reminders from natural language text
    """
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text input cannot be empty")
    
    result = process_text_with_ai(request.text)
    
    if result["errors"] and not result["reminders"]:
        # All reminders were invalid
        raise HTTPException(
            status_code=400,
            detail={
                "message": "Could not create any reminders",
                "errors": result["errors"]
            }
        )
    
    saved_reminders = []
    
    for item in result["reminders"]:
        # Convert Pydantic model to SQLModel
        db_reminder = Reminder(
            date=item.date,
            time=item.time,
            description=item.description
        )
        session.add(db_reminder)
        session.commit()
        session.refresh(db_reminder)
        saved_reminders.append(db_reminder)
    
    response_data = {
        "message": f"Successfully saved {len(saved_reminders)} reminder(s)",
        "reminders": [
            {
                "id": r.id,
                "date": r.date,
                "time": r.time,
                "description": r.description,
                "created_at": r.created_at.isoformat()
            }
            for r in saved_reminders
        ]
    }
    
    # Include warnings if some reminders were invalid
    if result["errors"]:
        response_data["warnings"] = result["errors"]
    
    return response_data

@router.get("/reminders/", response_model=List[ReminderResponse])
def read_reminders(session: Session = Depends(get_session)):
    reminders = session.exec(select(Reminder)).all()
    return reminders