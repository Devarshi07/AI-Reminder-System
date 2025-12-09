# app/services.py
import os
from datetime import datetime
from typing import List, Dict, Any
from openai import OpenAI
from .models import Reminder, ReminderList

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def validate_reminder_datetime(reminder: Reminder) -> Dict[str, Any]:
    try:
        reminder_datetime = datetime.strptime(
            f"{reminder.date} {reminder.time}", 
            "%d-%m-%Y %H:%M"
        )
        
        current_datetime = datetime.now()
        
        if reminder_datetime < current_datetime:
            return {
                "valid": False,
                "error": f"Cannot set reminder in the past. Reminder time: {reminder.date} at {reminder.time}"
            }
        
        return {"valid": True, "error": None}
    
    except ValueError as e:
        return {
            "valid": False,
            "error": f"Invalid date/time format: {str(e)}"
        }

def process_text_with_ai(text: str) -> List[Reminder]:
    
    current_time = datetime.now().strftime("%A, %d-%m-%Y at %H:%M")
    
    prompt = f"""
    You are a reminder assistant.

    Context:
    - Current date and time: {current_time}

    Your task:
    Extract all reminders from the user's text and structure them properly.

    Rules:
    1. Extract ALL reminders from the text (multiple if present)
    2. Date format: DD-MM-YYYY
    3. Time format: HH:MM in 24-hour format
    4. Default time: If no time is specified, use 09:00
    5. Resolve relative dates (tomorrow, next friday) to DD-MM-YYYY.
    6. Time conversions:
        - "8 AM" → "08:00"
        - "2:30 PM" → "14:30"
        - "noon" → "12:00"
        - "evening" → "18:00"
        - "night" → "20:00"
    7. Keep descriptions concise (max 100 characters)
    8. If date is ambiguous or unclear, use today's date
    9. If someone says next week of X week, then set the reminder to monday of that week.
    10. If Date or Time before current date and time, give error message "Cannot set reminder in the past."

    Example Input and Output:
    Input: Remind me to buy milk when I go grocery shopping tomorrow at 8 AM

    Reminder Saved by AI:

    Date: 09-12-2025

    Time: 8:00

    Description: Buy milk along with groceries.    
    
    """
    try:
        response = client.chat.completions.parse(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": text}
            ],
            temperature=0,
            response_format=ReminderList,
        )

        extracted_reminders = response.choices[0].message.parsed.reminders
    
        valid_reminders = []
        errors = []
        
        for reminder in extracted_reminders:
            validation = validate_reminder_datetime(reminder)
            
            if validation["valid"]:
                valid_reminders.append(reminder)
            else:
                errors.append(validation["error"])
        
        return {
            "reminders": valid_reminders,
            "errors": errors
        }

    except Exception as e:
        print(f"AI Error: {e}")
        return []