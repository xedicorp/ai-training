from datetime import datetime
from googleapiclient.discovery import build
from utils import get_calendar_service  # Handles OAuth 2.0

 
def create_event(summary, start_time, end_time):
    service = get_calendar_service()
    event = {
        'summary': summary,
        'start': {'dateTime': start_time, 'timeZone': 'Asia/Kolkata'},
        'end': {'dateTime': end_time, 'timeZone': 'Asia/Kolkata'}
    }
    result = service.events().insert(calendarId='primary', body=event).execute()
    return f"Event created: {result.get('htmlLink')}"