# knowledge_base.py
"""
Campus Knowledge Base - 20+ locations with descriptions, hours, and events
"""

KNOWLEDGE_BASE = {
    "Old Drummond Library": {
        "category": "library",
        "description": "Historic library with 24/7 study spaces, silent reading rooms, and computer access. Houses over 50,000 academic volumes.",
        "opening_hours": {
            "monday_friday": "08:00 - 22:00",
            "saturday": "10:00 - 18:00",
            "sunday": "12:00 - 20:00",
            "today": "08:00 - 22:00"
        },
        "location": "Central Campus, near Main Quad",
        "coordinates": {"lat": 53.4653, "lng": -2.2345},
        "events": [
            "Exam Prep Workshop - Every Tuesday 14:00",
            "Research Skills Seminar - Thursday 15:00",
            "Quiet Reading Hour - Saturday 11:00"
        ],
        "directions_from_adam_house": "Walk south on Oxford Road for 5 minutes, turn left on Brunswick Street. The library is on your right.",
        "directions_from_building_nine": "Head west along the main pathway, pass the cafeteria, turn right at the clock tower."
    },
    "Health and Wellbeing Centre": {
        "category": "health",
        "description": "Medical center offering GP services, mental health support, pharmacy, and wellness programs for students.",
        "opening_hours": {
            "monday_friday": "09:00 - 17:30",
            "saturday": "10:00 - 14:00",
            "sunday": "Closed",
            "today": "09:00 - 17:30"
        },
        "location": "North Campus, adjacent to Sports Complex",
        "coordinates": {"lat": 53.4678, "lng": -2.2389},
        "events": [
            "Yoga for Stress Relief - Monday 17:00",
            "Mental Health First Aid - Wednesday 13:00",
            "Wellness Workshop - Friday 12:00"
        ],
        "directions_from_bridge_house": "Walk north for 2 minutes, cross the pedestrian bridge. The centre is the glass building on your left.",
        "directions_from_adam_house": "Take the campus shuttle to North Campus stop, then walk 3 minutes east."
    },
    "Building NINE": {
        "category": "academic",
        "description": "Modern lecture hall complex with 12 seminar rooms, 3 lecture theatres, and collaborative study areas.",
        "opening_hours": {
            "monday_friday": "07:00 - 21:00",
            "saturday": "08:00 - 18:00",
            "sunday": "09:00 - 17:00",
            "today": "07:00 - 21:00"
        },
        "location": "East Campus, near Engineering Quad",
        "coordinates": {"lat": 53.4632, "lng": -2.2312},
        "events": [
            "Engineering Guest Lecture - Wednesday 14:00",
            "Study Skills Workshop - Thursday 11:00"
        ],
        "directions_from_crew_lab": "Walk east on the main corridor, Building NINE is the red brick building with a glass atrium.",
        "directions_from_adam_house": "Head east for 7 minutes, pass the cafeteria, Building NINE is on the corner."
    },
    "Institute for Academic Development (IAD)": {
        "category": "academic",
        "description": "Academic support center offering writing workshops, research methodology training, and supervisor meetings.",
        "opening_hours": {
            "monday_friday": "09:00 - 19:00",
            "saturday": "10:00 - 16:00",
            "sunday": "Closed",
            "today": "09:00 - 19:00"
        },
        "location": "West Campus, Level 3, Humanities Building",
        "coordinates": {"lat": 53.4645, "lng": -2.2367},
        "events": [
            "PhD Writing Retreat - Monday 10:00",
            "Research Methods Workshop - Tuesday 14:00",
            "Academic Writing Clinic - Friday 13:00"
        ],
        "directions_from_adam_house": "Walk west on University Avenue for 5 minutes, enter Humanities Building, take elevator to Level 3.",
        "directions_from_scholar_hotel": "Walk east for 3 minutes, cross the bridge, IAD is in the glass building."
    },
    "Pleasance Theatre": {
        "category": "entertainment",
        "description": "Performance venue hosting student theatre productions, concerts, film screenings, and cultural events.",
        "opening_hours": {
            "monday_friday": "10:00 - 22:00",
            "saturday": "12:00 - 23:00",
            "sunday": "12:00 - 20:00",
            "weekends": "12:00 - 22:00"
        },
        "location": "Pleasance Square, Entertainment District",
        "coordinates": {"lat": 53.4661, "lng": -2.2333},
        "events": [
            "Student Drama Festival - Friday 19:00",
            "Comedy Night - Saturday 20:00",
            "Film Screening: Campus Stories - Sunday 18:00"
        ],
        "directions": "From Main Quad, walk east on Pleasance Street for 8 minutes. The theatre is opposite the Student Union."
    },
    "Adam House": {
        "category": "academic",
        "description": "Business school building with lecture theatres, group study rooms, and a rooftop garden.",
        "opening_hours": {
            "monday_friday": "08:00 - 20:00",
            "saturday": "09:00 - 17:00",
            "sunday": "Closed",
            "today": "08:00 - 20:00"
        },
        "location": "Central Campus, adjacent to Business School",
        "coordinates": {"lat": 53.4649, "lng": -2.2351},
        "events": [
            "MBA Information Session - Tuesday 18:00",
            "Networking Breakfast - Wednesday 08:30",
            "Entrepreneurship Panel - Thursday 16:00"
        ],
        "directions": "Located on Oxford Road, opposite the main library."
    },
    "Crew Laboratory": {
        "category": "research",
        "description": "Research facility specializing in robotics, AI, and computer vision with state-of-the-art equipment.",
        "opening_hours": {
            "monday_friday": "09:00 - 18:00",
            "saturday": "10:00 - 15:00",
            "sunday": "Closed",
            "today": "09:00 - 18:00"
        },
        "location": "East Campus, Innovation District",
        "coordinates": {"lat": 53.4628, "lng": -2.2305},
        "events": [
            "Robotics Demo Day - Friday 14:00",
            "AI Research Seminar - Wednesday 11:00"
        ],
        "directions": "From Building NINE, walk east for 3 minutes. Crew Lab is the modern steel-and-glass building."
    },
    "Bridge House": {
        "category": "administrative",
        "description": "Student services center handling registrations, fee payments, visa support, and accommodation queries.",
        "opening_hours": {
            "monday_friday": "09:00 - 17:00",
            "saturday": "Closed",
            "sunday": "Closed",
            "today": "09:00 - 17:00"
        },
        "location": "South Campus, near River Bridge",
        "coordinates": {"lat": 53.4625, "lng": -2.2378},
        "events": [
            "Welcome Talk for New Students - Daily 10:00",
            "International Student Support Session - Thursday 15:00"
        ],
        "directions": "Cross the pedestrian bridge from Health Centre, Bridge House is the white building with blue accents."
    },
    "The Scholar Hotel": {
        "category": "accommodation",
        "description": "On-campus hotel for visiting academics, conference attendees, and student guests with restaurant and meeting rooms.",
        "opening_hours": {
            "monday_friday": "24/7 (reception)",
            "saturday": "24/7",
            "sunday": "24/7",
            "reception_close": "Never - 24/7 service"
        },
        "location": "West Campus, near Conference Centre",
        "coordinates": {"lat": 53.4652, "lng": -2.2391},
        "events": [
            "Academic Reception - Thursday 17:00",
            "Guest Lecture Series - Tuesday 19:00"
        ],
        "directions": "From IAD, walk west for 2 minutes. The Scholar Hotel is opposite the Conference Centre."
    },
    "Chrystal Macmillan Building": {
        "category": "academic",
        "description": "Social sciences building with lecture halls, departmental offices, and student common room.",
        "opening_hours": {
            "monday_friday": "08:30 - 19:00",
            "saturday": "09:00 - 16:00",
            "sunday": "Closed",
            "today": "08:30 - 19:00"
        },
        "location": "North Campus, George Square",
        "coordinates": {"lat": 53.4685, "lng": -2.2356},
        "events": [
            "Sociology Seminar - Wednesday 13:00",
            "Politics Debate - Thursday 17:00",
            "Student Social - Friday 18:00"
        ],
        "directions": "From Health Centre, walk north for 5 minutes. The building is on George Square."
    },
    "John Murray Building": {
        "category": "academic",
        "description": "Engineering and physical sciences building with labs, workshops, and a large lecture theatre.",
        "opening_hours": {
            "monday_friday": "08:00 - 20:00",
            "saturday": "09:00 - 17:00",
            "sunday": "Closed",
            "today": "08:00 - 20:00"
        },
        "location": "East Campus, Engineering Precinct",
        "coordinates": {"lat": 53.4635, "lng": -2.2298},
        "events": [
            "Physics Colloquium - Monday 16:00",
            "Engineering Project Showcase - Wednesday 14:00",
            "Academic Seminar - Thursday 11:00"
        ],
        "directions": "From Building NINE, walk east for 2 minutes. John Murray is the tall brick building."
    },
    "Alrick Building": {
        "category": "administrative",
        "description": "University administration and registrar's office handling transcripts, certifications, and academic records.",
        "opening_hours": {
            "monday_friday": "10:00 - 16:00",
            "saturday": "Closed",
            "sunday": "Closed",
            "today": "10:00 - 16:00"
        },
        "location": "Central Campus, Old College",
        "coordinates": {"lat": 53.4667, "lng": -2.2334},
        "events": [],
        "directions": "Behind the main quad, next to the clock tower."
    },
    "Newconference Hall": {
        "category": "events",
        "description": "Modern conference venue with multiple halls, breakout rooms, and catering facilities for large events.",
        "opening_hours": {
            "monday_friday": "08:00 - 22:00",
            "saturday": "09:00 - 20:00",
            "sunday": "09:00 - 18:00",
            "today": "08:00 - 22:00"
        },
        "location": "South Campus, Conference District",
        "coordinates": {"lat": 53.4618, "lng": -2.2367},
        "events": [
            "Annual Research Conference - Friday 09:00",
            "Innovation Summit - Next Tuesday 10:00",
            "Career Fair - Thursday 11:00"
        ],
        "directions": "From Bridge House, walk south for 4 minutes."
    },
    "Basket Ball Court": {
        "category": "sports",
        "description": "Outdoor basketball courts with floodlights for evening play, open to all students.",
        "opening_hours": {
            "monday_friday": "08:00 - 22:00",
            "saturday": "09:00 - 20:00",
            "sunday": "10:00 - 18:00",
            "today": "08:00 - 22:00"
        },
        "location": "Sports Precinct, behind Gym",
        "coordinates": {"lat": 53.4672, "lng": -2.2377},
        "events": [
            "Pickup Basketball - Daily 17:00",
            "Inter-College Tournament - Saturday 14:00"
        ],
        "directions": "Behind the Health Centre, follow the path to the sports field."
    }
}

# Add more locations to reach 20+
ADDITIONAL_LOCATIONS = {
    "Student Union Building": {
        "category": "social",
        "description": "Hub of student life with cafes, bars, study spaces, and society offices.",
        "opening_hours": {
            "monday_friday": "08:00 - 23:00",
            "saturday": "10:00 - 22:00",
            "sunday": "10:00 - 20:00",
            "today": "08:00 - 23:00"
        },
        "location": "Central Campus, Main Square",
        "coordinates": {"lat": 53.4658, "lng": -2.2342},
        "events": [
            "Welcome Party - Friday 20:00",
            "Society Fair - Wednesday 12:00"
        ],
        "directions": "Between Adam House and Pleasance Theatre."
    },
    "Science Library": {
        "category": "library",
        "description": "Specialized science and engineering library with 24/7 study pods.",
        "opening_hours": {
            "monday_friday": "08:00 - 00:00",
            "saturday": "10:00 - 22:00",
            "sunday": "10:00 - 22:00",
            "today": "08:00 - 00:00"
        },
        "location": "East Campus, Science Precinct",
        "coordinates": {"lat": 53.4629, "lng": -2.2301},
        "events": ["Data Science Workshop - Tuesday 15:00"],
        "directions": "Next to Crew Laboratory."
    },
    "Campus Cafeteria": {
        "category": "dining",
        "description": "Main dining facility serving hot meals, sandwiches, coffee, and snacks.",
        "opening_hours": {
            "monday_friday": "07:30 - 20:00",
            "saturday": "09:00 - 18:00",
            "sunday": "10:00 - 16:00",
            "today": "07:30 - 20:00"
        },
        "location": "Central Campus, Main Building Ground Floor",
        "coordinates": {"lat": 53.4651, "lng": -2.2349},
        "events": ["International Food Festival - Friday 12:00"],
        "directions": "Ground floor of Main Building, opposite the library entrance."
    },
    "Reception": {
        "category": "administrative",
        "description": "Main campus reception for visitor information, lost and found, and general inquiries.",
        "opening_hours": {
            "monday_friday": "08:00 - 20:00",
            "saturday": "09:00 - 17:00",
            "sunday": "10:00 - 16:00",
            "today": "08:00 - 20:00"
        },
        "location": "Main Entrance, Welcome Centre",
        "coordinates": {"lat": 53.4660, "lng": -2.2350},
        "events": [],
        "directions": "At the main gate, first building on your left."
    }
}

KNOWLEDGE_BASE.update(ADDITIONAL_LOCATIONS)

# Intent mapping for queries
INTENT_MAPPING = {
    "find_location": "📍 Location Information",
    "ask_hours": "⏰ Opening Hours",
    "ask_events": "🎉 Events",
    "request_directions": "🗺️ Directions"
}

def get_building_info(building_name):
    """Retrieve building information from knowledge base"""
    for name, info in KNOWLEDGE_BASE.items():
        if building_name.lower() in name.lower() or name.lower() in building_name.lower():
            return name, info
    return None, None

def search_buildings(query):
    """Search for buildings matching query"""
    results = []
    query_lower = query.lower()
    for name, info in KNOWLEDGE_BASE.items():
        if (query_lower in name.lower() or 
            query_lower in info['category'].lower() or
            any(query_lower in event.lower() for event in info['events'])):
            results.append((name, info))
    return results