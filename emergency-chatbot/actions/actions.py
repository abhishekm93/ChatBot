from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet, FollowupAction, ConversationPaused
from rasa_sdk.types import DomainDict
import requests
import json
from datetime import datetime
import uuid

class ActionValidateEmergency(Action):
    def name(self) -> Text:
        return "action_validate_emergency"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: DomainDict) -> List[Dict[Text, Any]]:
        
        emergency_type = tracker.get_slot("emergency_type")
        
        if not emergency_type:
            dispatcher.utter_message(text="Please specify what type of emergency you're experiencing.")
            return []
        
        # Generate case ID
        case_id = f"EMG-{datetime.now().strftime('%Y%m%d')}-{str(uuid.uuid4())[:8]}"
        
        dispatcher.utter_message(text=f"✅ Emergency logged with Case ID: {case_id}")
        
        return [
            SlotSet("case_id", case_id),
            SlotSet("conversation_step", "emergency_type")
        ]

class ActionAssessRisk(Action):
    def name(self) -> Text:
        return "action_assess_risk"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: DomainDict) -> List[Dict[Text, Any]]:
        
        emergency_type = tracker.get_slot("emergency_type")
        severity = tracker.get_slot("emergency_severity")
        
        # Map severity to risk level
        severity_mapping = {
            "1": "low",
            "mild": "low",
            "2": "medium",
            "moderate": "medium",
            "3": "high",
            "severe": "high",
            "4": "critical",
            "critical": "critical"
        }
        
        risk_level = "unknown"
        requires_immediate_help = False
        
        if severity:
            risk_level = severity_mapping.get(str(severity).lower(), "unknown")
            
            if risk_level in ["high", "critical"]:
                requires_immediate_help = True
                dispatcher.utter_message(
                    text=f"🚨 **{risk_level.upper()} RISK LEVEL DETECTED**\n\n"
                         f"Emergency services have been alerted. Follow instructions carefully."
                )
        
        return [
            SlotSet("risk_level", risk_level),
            SlotSet("requires_immediate_help", requires_immediate_help),
            SlotSet("conversation_step", "instructions")
        ]

class ActionFindShelters(Action):
    def name(self) -> Text:
        return "action_find_shelters"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: DomainDict) -> List[Dict[Text, Any]]:
        
        location = tracker.get_slot("user_location")
        
        if not location:
            dispatcher.utter_message(text="I need your location to find nearby shelters.")
            return [FollowupAction("utter_ask_location")]
        
        # Mock shelter data
        shelters = [
            {"name": "Central Emergency Shelter", "address": "123 Safety Ave", "capacity": "200", "phone": "555-0123"},
            {"name": "Red Cross Center", "address": "456 Aid Blvd", "capacity": "150", "phone": "555-0456"},
            {"name": "Community Evacuation Center", "address": "789 Hope Street", "capacity": "100", "phone": "555-0789"}
        ]
        
        message = f"🏠 **Emergency Shelters near {location}:**\n\n"
        for i, shelter in enumerate(shelters, 1):
            message += f"{i}. **{shelter['name']}**\n"
            message += f"   📍 {shelter['address']}\n"
            message += f"   👥 Capacity: {shelter['capacity']} people\n"
            message += f"   📞 {shelter['phone']}\n\n"
        
        message += "**Before going to a shelter:**\n"
        message += "• Bring medications and essentials\n"
        message += "• Wear a mask if available\n"
        message += "• Follow COVID-19 guidelines if applicable\n"
        message += "• Stay 6 feet from others\n"
        
        dispatcher.utter_message(text=message)
        
        return [SlotSet("conversation_step", "shelter_info")]

class ActionEscalateToHuman(Action):
    def name(self) -> Text:
        return "action_escalate_to_human"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: DomainDict) -> List[Dict[Text, Any]]:
        
        case_id = tracker.get_slot("case_id") or f"EMG-{datetime.now().strftime('%H%M%S')}"
        emergency_type = tracker.get_slot("emergency_type")
        location = tracker.get_slot("user_location") or "Location not provided"
        risk_level = tracker.get_slot("risk_level") or "unknown"
        
        # Log escalation (in production, this would connect to a real system)
        escalation_log = {
            "case_id": case_id,
            "emergency_type": emergency_type,
            "location": location,
            "risk_level": risk_level,
            "timestamp": datetime.now().isoformat(),
            "status": "escalated_to_human"
        }
        
        print(f"📞 HUMAN ESCALATION: {json.dumps(escalation_log, indent=2)}")
        
        return [
            SlotSet("conversation_step", "handover"),
            ConversationPaused()
        ]

class ActionSetConversationStep(Action):
    def name(self) -> Text:
        return "action_set_conversation_step"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: DomainDict) -> List[Dict[Text, Any]]:
        
        step = tracker.get_slot("conversation_step") or "greeting"
        
        return [SlotSet("conversation_step", step)]