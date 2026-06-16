# fusion.py
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import re

class MultimodalFusion:
    def __init__(self, knowledge_base, intent_classifier, image_processor):
        self.knowledge_base = knowledge_base
        self.intent_classifier = intent_classifier
        self.image_processor = image_processor
        
    def extract_entities(self, text):
        """Extract building names and entities from text"""
        buildings = []
        for building_name in self.knowledge_base.keys():
            if building_name.lower() in text.lower():
                buildings.append(building_name)
        
        # Look for partial matches
        if not buildings:
            building_keywords = {
                'library': ['Old Drummond Library', 'Science Library'],
                'health': ['Health and Wellbeing Centre'],
                'theatre': ['Pleasance Theatre'],
                'hotel': ['The Scholar Hotel'],
                'centre': ['Health and Wellbeing Centre', 'Newconference Hall'],
                'building': ['Building NINE', 'John Murray Building', 'Chrystal Macmillan Building'],
                'lab': ['Crew Laboratory'],
                'house': ['Adam House', 'Bridge House'],
            }
            
            for keyword, possible_buildings in building_keywords.items():
                if keyword in text.lower():
                    buildings.extend(possible_buildings)
        
        return list(set(buildings))
    
    def extract_direction_entities(self, text):
        """Extract start and end locations for directions"""
        # Pattern: from X to Y
        pattern = r'from\s+([\w\s]+?)\s+to\s+([\w\s]+?)(?:\?|\.|$)'
        match = re.search(pattern, text, re.IGNORECASE)
        
        if match:
            start = match.group(1).strip()
            end = match.group(2).strip()
            return start, end
        
        # Pattern: between X and Y
        pattern2 = r'between\s+([\w\s]+?)\s+and\s+([\w\s]+?)(?:\?|\.|$)'
        match2 = re.search(pattern2, text, re.IGNORECASE)
        
        if match2:
            start = match2.group(1).strip()
            end = match2.group(2).strip()
            return start, end
        
        return None, None
    
    def process_query(self, text=None, image_path=None, audio_text=None):
        """
        Process multimodal query and return response
        """
        # Get input text from any modality
        input_text = text or audio_text
        
        if not input_text and not image_path:
            return {"error": "No input provided"}
        
        # Determine intent
        intent_result = None
        if input_text:
            intent_result = self.intent_classifier.predict(input_text)
            intent = intent_result['intent']
        else:
            intent = "find_location"  # Default for image-only queries
        
        # Extract entities
        buildings = []
        if input_text:
            buildings = self.extract_entities(input_text)
        
        # Handle image input
        image_matches = []
        if image_path:
            image_matches = self.image_processor.process_image(image_path)
            if image_matches and not buildings:
                # Use image recognition result
                buildings = [image_matches[0]['building']]
        
        # Generate response based on intent
        response = self._generate_response(intent, buildings, input_text, image_matches)
        response['intent'] = intent
        response['intent_confidence'] = intent_result['confidence'] if intent_result else None
        
        return response
    
    def _generate_response(self, intent, buildings, query_text, image_matches):
        """Generate appropriate response based on intent"""
        
        if not buildings:
            # No building identified
            if image_matches:
                return {
                    "building": image_matches[0]['building'],
                    "confidence": image_matches[0]['confidence'],
                    "message": f"I think this might be {image_matches[0]['building']}. Can you confirm?"
                }
            else:
                return {
                    "message": "I couldn't identify the building. Could you please specify which building you're asking about?",
                    "suggested_buildings": list(self.knowledge_base.keys())[:5]
                }
        
        building_name = buildings[0]
        building_info = self.knowledge_base.get(building_name)
        
        if not building_info:
            return {"message": f"I don't have information about {building_name}. Please try another building."}
        
        if intent == "find_location":
            return {
                "building": building_name,
                "category": building_info['category'],
                "description": building_info['description'],
                "location": building_info['location'],
                "coordinates": building_info['coordinates'],
                "message": f"📍 **{building_name}**\n\n{building_info['description']}\n\n**Location:** {building_info['location']}"
            }
        
        elif intent == "ask_hours":
            hours = building_info['opening_hours']
            hours_text = "\n".join([f"• {k.replace('_', ' ').title()}: {v}" for k, v in hours.items()])
            return {
                "building": building_name,
                "hours": hours,
                "message": f"⏰ **{building_name} Opening Hours**\n\n{hours_text}"
            }
        
        elif intent == "ask_events":
            events = building_info