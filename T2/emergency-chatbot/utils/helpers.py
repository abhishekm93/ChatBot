import json
from datetime import datetime
from typing import Dict, List

def format_emergency_message(message_type: str, data: Dict) -> str:
    """Format emergency messages with proper structure"""
    templates = {
        "shelter": "🏠 **Emergency Shelters:**\n{details}",
        "instructions": "📋 **Emergency Instructions:**\n{details}",
        "medical": "🏥 **Medical Guidance:**\n{details}",
        "evacuation": "🚨 **Evacuation Notice:**\n{details}",
        "update": "📢 **Emergency Update:**\n{details}"
    }
    
    template = templates.get(message_type, "{details}")
    return template.format(details=data.get("message", ""))

def log_emergency_event(event_type: str, data: Dict) -> None:
    """Log emergency events to file"""
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "event_type": event_type,
        "data": data
    }
    
    try:
        with open("emergency_logs.json", "a") as f:
            f.write(json.dumps(log_entry) + "\n")
    except Exception as e:
        print(f"Error logging event: {e}")

def validate_location(location: str) -> bool:
    """Simple location validation"""
    if not location or len(location.strip()) < 2:
        return False
    
    # Basic validation - can be extended with geocoding API
    invalid_terms = ["test", "fake", "example", "asdf"]
    return not any(term in location.lower() for term in invalid_terms)

def calculate_response_time(start_time: datetime) -> float:
    """Calculate response time in seconds"""
    return (datetime.now() - start_time).total_seconds()