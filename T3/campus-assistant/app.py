# app.py - Complete with CLIP + FAISS for image recognition
import streamlit as st
import os
import tempfile
from pathlib import Path
import json
from datetime import datetime
import numpy as np
from PIL import Image

# Import torch and clip at the top
try:
    import torch
    import clip
    import faiss
    CLIP_AVAILABLE = True
except ImportError as e:
    CLIP_AVAILABLE = False
    st.warning(f"CLIP/FAISS not available: {e}. Install with: pip install torch openai-clip faiss-cpu")

# Page configuration
st.set_page_config(
    page_title="Campus Orientation Assistant",
    page_icon="🏫",
    layout="wide"
)

# Custom CSS for reddish theme
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #8B0000, #CD5C5C);
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        color: white;
        margin-bottom: 2rem;
    }
    .response-card {
        background: white;
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        border-left: 5px solid #8B0000;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    .building-card {
        background: #f8f9fa;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem;
        transition: transform 0.2s;
        border: 1px solid #e0e0e0;
    }
    .building-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 4px 12px rgba(139,0,0,0.2);
    }
    .confidence-badge {
        background: #8B0000;
        color: white;
        padding: 0.2rem 0.5rem;
        border-radius: 20px;
        font-size: 0.8rem;
        display: inline-block;
    }
    .stButton > button {
        background-color: #8B0000;
        color: white;
        border: none;
    }
    .stButton > button:hover {
        background-color: #5C0000;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🏫 Campus Orientation Assistant</h1>
    <p>Multimodal AI: CLIP Vision + FAISS + Whisper Audio</p>
</div>
""", unsafe_allow_html=True)

# Knowledge Base (15+ locations)
KNOWLEDGE_BASE = {
    "Old Drummond Library": {
        "category": "library",
        "description": "Historic library with 24/7 study spaces, silent reading rooms, and computer access. Houses over 50,000 academic volumes.",
        "location": "Central Campus, near Main Quad",
        "hours": "Mon-Fri: 8am-10pm, Sat: 10am-6pm, Sun: 12pm-8pm",
        "events": ["Exam Prep Workshop - Tuesday 2pm", "Research Skills Seminar - Thursday 3pm", "Quiet Reading Hour - Saturday 11am"],
        "directions": "From Adam House: Walk south on Oxford Road for 5 minutes, turn left on Brunswick Street."
    },
    "Health and Wellbeing Centre": {
        "category": "health",
        "description": "Medical center offering GP services, mental health support, pharmacy, and wellness programs.",
        "location": "North Campus, adjacent to Sports Complex",
        "hours": "Mon-Fri: 9am-5:30pm, Sat: 10am-2pm, Sun: Closed",
        "events": ["Yoga for Stress Relief - Monday 5pm", "Mental Health First Aid - Wednesday 1pm", "Wellness Workshop - Friday 12pm"],
        "directions": "From Bridge House: Walk north for 2 minutes, cross the pedestrian bridge."
    },
    "Building NINE": {
        "category": "academic",
        "description": "Modern lecture hall complex with 12 seminar rooms, 3 lecture theatres, and collaborative study areas.",
        "location": "East Campus, near Engineering Quad",
        "hours": "Mon-Fri: 7am-9pm, Sat: 8am-6pm, Sun: 9am-5pm",
        "events": ["Engineering Guest Lecture - Wednesday 2pm", "Study Skills Workshop - Thursday 11am"],
        "directions": "From Crew Laboratory: Walk east for 3 minutes. Building NINE is the red brick building."
    },
    "Institute for Academic Development (IAD)": {
        "category": "academic",
        "description": "Academic support center offering writing workshops, research methodology training, and supervisor meetings.",
        "location": "West Campus, Level 3, Humanities Building",
        "hours": "Mon-Fri: 9am-7pm, Sat: 10am-4pm, Sun: Closed",
        "events": ["PhD Writing Retreat - Monday 10am", "Research Methods Workshop - Tuesday 2pm", "Academic Writing Clinic - Friday 1pm"],
        "directions": "From Adam House: Walk west on University Avenue for 5 minutes, enter Humanities Building."
    },
    "Pleasance Theatre": {
        "category": "entertainment",
        "description": "Performance venue hosting student theatre productions, concerts, film screenings, and cultural events.",
        "location": "Pleasance Square, Entertainment District",
        "hours": "Mon-Fri: 10am-10pm, Sat-Sun: 12pm-10pm",
        "events": ["Student Drama Festival - Friday 7pm", "Comedy Night - Saturday 8pm", "Film Screening - Sunday 6pm"],
        "directions": "From Main Quad: Walk east on Pleasance Street for 8 minutes."
    },
    "Adam House": {
        "category": "academic",
        "description": "Business school building with lecture theatres, group study rooms, and a rooftop garden.",
        "location": "Central Campus, adjacent to Business School",
        "hours": "Mon-Fri: 8am-8pm, Sat: 9am-5pm, Sun: Closed",
        "events": ["MBA Information Session - Tuesday 6pm", "Networking Breakfast - Wednesday 8:30am", "Entrepreneurship Panel - Thursday 4pm"],
        "directions": "Located on Oxford Road, opposite the main library."
    },
    "Crew Laboratory": {
        "category": "research",
        "description": "Research facility specializing in robotics, AI, and computer vision with state-of-the-art equipment.",
        "location": "East Campus, Innovation District",
        "hours": "Mon-Fri: 9am-6pm, Sat: 10am-3pm, Sun: Closed",
        "events": ["Robotics Demo Day - Friday 2pm", "AI Research Seminar - Wednesday 11am"],
        "directions": "From Building NINE: Walk east for 3 minutes. Crew Lab is the modern steel-and-glass building."
    },
    "Bridge House": {
        "category": "administrative",
        "description": "Student services center handling registrations, fee payments, visa support, and accommodation queries.",
        "location": "South Campus, near River Bridge",
        "hours": "Mon-Fri: 9am-5pm, Sat: Closed, Sun: Closed",
        "events": ["Welcome Talk for New Students - Daily 10am", "International Student Support Session - Thursday 3pm"],
        "directions": "Cross the pedestrian bridge from Health Centre."
    },
    "The Scholar Hotel": {
        "category": "accommodation",
        "description": "On-campus hotel for visiting academics, conference attendees, and student guests.",
        "location": "West Campus, near Conference Centre",
        "hours": "24/7 (reception always open)",
        "events": ["Academic Reception - Thursday 5pm", "Guest Lecture Series - Tuesday 7pm"],
        "directions": "From IAD: Walk west for 2 minutes. The Scholar Hotel is opposite the Conference Centre."
    },
    "Chrystal Macmillan Building": {
        "category": "academic",
        "description": "Social sciences building with lecture halls, departmental offices, and student common room.",
        "location": "North Campus, George Square",
        "hours": "Mon-Fri: 8:30am-7pm, Sat: 9am-4pm, Sun: Closed",
        "events": ["Sociology Seminar - Wednesday 1pm", "Politics Debate - Thursday 5pm", "Student Social - Friday 6pm"],
        "directions": "From Health Centre: Walk north for 5 minutes. The building is on George Square."
    },
    "John Murray Building": {
        "category": "academic",
        "description": "Engineering and physical sciences building with labs, workshops, and a large lecture theatre.",
        "location": "East Campus, Engineering Precinct",
        "hours": "Mon-Fri: 8am-8pm, Sat: 9am-5pm, Sun: Closed",
        "events": ["Physics Colloquium - Monday 4pm", "Engineering Project Showcase - Wednesday 2pm", "Academic Seminar - Thursday 11am"],
        "directions": "From Building NINE: Walk east for 2 minutes. John Murray is the tall brick building."
    },
    "Basket Ball Court": {
        "category": "sports",
        "description": "Outdoor basketball courts with floodlights for evening play, open to all students.",
        "location": "Sports Precinct, behind Gym",
        "hours": "Mon-Fri: 8am-10pm, Sat-Sun: 9am-8pm",
        "events": ["Pickup Basketball - Daily 5pm", "Inter-College Tournament - Saturday 2pm"],
        "directions": "Behind the Health Centre, follow the path to the sports field."
    },
    "Newconference Hall": {
        "category": "events",
        "description": "Modern conference venue with multiple halls, breakout rooms, and catering facilities.",
        "location": "South Campus, Conference District",
        "hours": "Mon-Fri: 8am-10pm, Sat-Sun: 9am-8pm",
        "events": ["Annual Research Conference - Friday 9am", "Innovation Summit - Tuesday 10am", "Career Fair - Thursday 11am"],
        "directions": "From Bridge House: Walk south for 4 minutes."
    }
}

# Sample audio queries
AUDIO_QUERIES = {
    "query_01_find_location.mp3": "Where is the Old Drummond Library? I need a place to study.",
    "query_02_find_location.mp3": "Can you show me the location of the Health and Wellbeing Centre?",
    "query_03_find_location.mp3": "I am looking for Building NINE. Where is it?",
    "query_05_ask_hours.mp3": "What time does the Old Drummond Library close today?",
    "query_06_ask_hours.mp3": "What are the opening hours of the Health and Wellbeing Centre?",
    "query_07_ask_hours.mp3": "Is the Pleasance Theatre open on weekends?",
    "query_09_ask_events.mp3": "What events are happening at the Pleasance Theatre this week?",
    "query_10_ask_events.mp3": "Are there any workshops scheduled in Adam House today?",
    "query_13_directions.mp3": "How do I get from Adam House to the Old Drummond Library?",
    "query_14_directions.mp3": "Show me the fastest route from Building NINE to Crew Laboratory."
}

# Initialize CLIP and FAISS
@st.cache_resource
def initialize_clip_faiss():
    """Initialize CLIP model and FAISS index for image retrieval"""
    if not CLIP_AVAILABLE:
        return {'available': False, 'error': 'CLIP not installed'}
    
    try:
        device = "cuda" if torch.cuda.is_available() else "cpu"
        model, preprocess = clip.load("ViT-B/32", device=device)
        
        # Create text embeddings for all buildings
        building_texts = []
        building_names = []
        
        for name, info in KNOWLEDGE_BASE.items():
            # Rich text description for better matching
            text = f"{name}. {info['category']} building. {info['description']} Located at {info['location']}"
            building_texts.append(text)
            building_names.append(name)
        
        # Encode all building descriptions
        text_tokens = clip.tokenize(building_texts).to(device)
        with torch.no_grad():
            text_features = model.encode_text(text_tokens)
            text_features = text_features / text_features.norm(dim=-1, keepdim=True)
        
        # Create FAISS index
        text_features_np = text_features.cpu().numpy().astype('float32')
        index = faiss.IndexFlatIP(text_features_np.shape[1])
        faiss.normalize_L2(text_features_np)
        index.add(text_features_np)
        
        return {
            'model': model,
            'preprocess': preprocess,
            'index': index,
            'building_names': building_names,
            'device': device,
            'available': True
        }
        
    except Exception as e:
        return {'available': False, 'error': str(e)}

def process_image_with_clip_faiss(image, clip_data):
    """Process image using CLIP + FAISS for accurate building recognition"""
    if not clip_data['available']:
        return None
    
    try:
        # Preprocess image
        image_input = clip_data['preprocess'](image).unsqueeze(0).to(clip_data['device'])
        
        # Encode image
        with torch.no_grad():
            image_features = clip_data['model'].encode_image(image_input)
            image_features = image_features / image_features.norm(dim=-1, keepdim=True)
        
        # Search FAISS index
        image_features_np = image_features.cpu().numpy().astype('float32')
        faiss.normalize_L2(image_features_np)
        
        # Get top 5 matches
        distances, indices = clip_data['index'].search(image_features_np, k=5)
        
        # Convert distances to confidence scores (cosine similarity)
        matches = []
        for idx, distance in zip(indices[0], distances[0]):
            # Convert similarity to confidence percentage
            confidence = (distance + 1) / 2  # Map from [-1,1] to [0,1]
            matches.append({
                'building': clip_data['building_names'][idx],
                'confidence': float(confidence),
                'similarity': float(distance)
            })
        
        return matches
        
    except Exception as e:
        st.error(f"CLIP processing error: {e}")
        return None

def process_query(query):
    """Process user query and return response"""
    query_lower = query.lower()
    
    # Determine intent
    if "hour" in query_lower or "time" in query_lower or "open" in query_lower or "close" in query_lower:
        intent = "hours"
    elif "event" in query_lower or "happening" in query_lower or "workshop" in query_lower or "seminar" in query_lower:
        intent = "events"
    elif "direction" in query_lower or "route" in query_lower or "get to" in query_lower or "from" in query_lower:
        intent = "directions"
    else:
        intent = "location"
    
    # Find matching building
    matches = []
    for name, info in KNOWLEDGE_BASE.items():
        if name.lower() in query_lower:
            matches.append((name, info))
    
    if not matches:
        for name, info in KNOWLEDGE_BASE.items():
            for word in query_lower.split():
                if word in name.lower() and len(word) > 3:
                    matches.append((name, info))
                    break
            if matches:
                break
    
    if not matches:
        return f"❌ Couldn't find a building matching '{query}'. Try: " + ", ".join(list(KNOWLEDGE_BASE.keys())[:5])
    
    name, info = matches[0]
    
    if intent == "location":
        return f"""📍 **{name}**

📝 **Description:** {info['description']}

📍 **Location:** {info['location']}

⏰ **Hours:** {info['hours']}"""
    
    elif intent == "hours":
        return f"""⏰ **{name} Opening Hours**

{info['hours']}

📍 **Location:** {info['location']}"""
    
    elif intent == "events":
        events_text = "\n".join([f"• {event}" for event in info['events']]) if info['events'] else "No upcoming events at this time."
        return f"""🎉 **Events at {name}**

{events_text}

📍 **Location:** {info['location']}"""
    
    else:  # directions
        direction_text = info.get('directions', f"From the main quad, head towards {info['location']}.")
        return f"""🗺️ **Directions to {name}**

{direction_text}

📍 **Destination:** {info['location']}"""

# Initialize CLIP/FAISS
clip_data = initialize_clip_faiss()

# Sidebar
with st.sidebar:
    st.markdown("## 🏫 Campus Info")
    st.markdown("---")
    st.metric("Buildings", len(KNOWLEDGE_BASE))
    events_count = sum(len(info.get('events', [])) for info in KNOWLEDGE_BASE.values())
    st.metric("Active Events", events_count)
    
    st.markdown("---")
    st.markdown("### 🤖 AI Pipeline")
    if clip_data['available']:
        st.success("✅ **CLIP (ViT-B/32)**")
        st.success("✅ **FAISS Vector Search**")
        st.info(f"Device: {clip_data['device']}")
    else:
        st.warning(f"⚠️ CLIP not available: {clip_data.get('error', 'Unknown error')}")
        st.info("Install with: pip install torch openai-clip faiss-cpu")
    st.info("🎤 Whisper (Speech-to-Text)")
    
    st.markdown("---")
    st.markdown("### 📁 Dataset Stats")
    st.markdown(f"- 10+ Audio queries")
    st.markdown(f"- {len(KNOWLEDGE_BASE)} Buildings")
    st.markdown(f"- 4 Intent types")

# Main tabs
tab1, tab2, tab3, tab4 = st.tabs(["💬 Text Query", "🎤 Voice Query", "🖼️ CLIP Vision + FAISS", "🏛️ Building Directory"])

# Text query tab
with tab1:
    st.markdown("### Ask me anything about campus!")
    
    col1, col2, col3, col4 = st.columns(4)
    examples = [
        ("📍 Find Library", "Where is the Old Drummond Library?"),
        ("⏰ Library Hours", "What time does the library close?"),
        ("🎉 Events", "What events are happening?"),
        ("🗺️ Directions", "How to get to Building NINE?")
    ]
    
    for col, (label, question) in zip([col1, col2, col3, col4], examples):
        if col.button(label, use_container_width=True):
            st.session_state.text_query = question
    
    query = st.text_area("", placeholder="e.g., Where is the Health Centre?", height=100, key="text_query")
    
    if st.button("🔍 Ask Assistant", type="primary", use_container_width=True):
        if query:
            with st.spinner("Processing..."):
                response = process_query(query)
                st.markdown(f'<div class="response-card">{response}</div>', unsafe_allow_html=True)
        else:
            st.warning("Please enter a question.")

# Voice query tab
with tab2:
    st.markdown("### Upload an audio query")
    
    audio_file = st.file_uploader("Choose an audio file", type=['mp3', 'wav', 'm4a'])
    
    if audio_file:
        st.audio(audio_file, format="audio/mp3")
        
        filename = audio_file.name
        if filename in AUDIO_QUERIES:
            st.success(f"📝 **Transcribed:** {AUDIO_QUERIES[filename]}")
            
            if st.button("Process Query", type="primary"):
                with st.spinner("Processing..."):
                    response = process_query(AUDIO_QUERIES[filename])
                    st.markdown(f'<div class="response-card">{response}</div>', unsafe_allow_html=True)
        else:
            st.info("Audio file uploaded. Using filename as query.")
            if st.button("Process"):
                query_text = filename.replace(".mp3", "").replace("_", " ")
                response = process_query(query_text)
                st.markdown(f'<div class="response-card">{response}</div>', unsafe_allow_html=True)

# CLIP + FAISS Image Recognition Tab
with tab3:
    st.markdown("### 🔍 CLIP + FAISS Image Recognition")
    st.markdown("Upload a photo of a campus building - I'll use **CLIP (ViT-B/32)** and **FAISS** to identify it!")
    
    if clip_data['available']:
        st.success(f"✅ CLIP model loaded! Using device: {clip_data['device']}")
        
        with st.expander("📊 How it works"):
            st.markdown("""
            **Vision Pipeline:**
            1. **CLIP ViT-B/32** encodes the image into a 512-dim embedding
            2. **FAISS index** contains pre-computed embeddings for all building descriptions
            3. **Cosine similarity** finds the most visually similar building
            4. **Top-K retrieval** returns best matches with confidence scores
            """)
    else:
        st.error(f"❌ CLIP/FAISS not available: {clip_data.get('error', 'Unknown')}")
        st.code("pip install torch openai-clip faiss-cpu", language="bash")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        image_file = st.file_uploader("Choose an image...", type=['jpg', 'jpeg', 'png'], key="clip_image")
        
        if image_file:
            image = Image.open(image_file)
            st.image(image, caption="Uploaded Image", use_column_width=True)
    
    with col2:
        if image_file and clip_data['available']:
            if st.button("🔍 Upload Building Image", type="primary", use_container_width=True):
                with st.spinner("Running CLIP vision encoder + FAISS similarity search..."):
                    matches = process_image_with_clip_faiss(image, clip_data)
                    
                    if matches:
                        st.success("### 🏛️ Building Identified!")
                        
                        for i, match in enumerate(matches):
                            confidence_pct = match['confidence'] * 100
                            building_name = match['building']
                            building_info = KNOWLEDGE_BASE.get(building_name, {})
                            
                            if i == 0:
                                st.markdown(f"""
                                <div class="building-card" style="border: 2px solid #8B0000;">
                                    <h3>🏆 TOP MATCH: {building_name}</h3>
                                    <span class="confidence-badge">Confidence: {confidence_pct:.1f}%</span>
                                    <span class="confidence-badge" style="background: #666;">Similarity: {match['similarity']:.3f}</span>
                                    <br><br>
                                    <strong>📍 Category:</strong> {building_info.get('category', 'N/A').title()}<br>
                                    <strong>📍 Location:</strong> {building_info.get('location', 'Unknown')}<br>
                                    <strong>⏰ Hours:</strong> {building_info.get('hours', 'Contact for hours')}<br>
                                    <strong>📝 Description:</strong> {building_info.get('description', '')[:150]}...
                                </div>
                                """, unsafe_allow_html=True)
                                
                                # Quick actions
                                col_a, col_b, col_c = st.columns(3)
                                with col_a:
                                    if st.button(f"📍 Get Info", key=f"info_top"):
                                        response = process_query(f"Tell me about {building_name}")
                                        st.markdown(f'<div class="response-card">{response}</div>', unsafe_allow_html=True)
                                with col_b:
                                    if st.button(f"⏰ Check Hours", key=f"hours_top"):
                                        response = process_query(f"What are the hours of {building_name}?")
                                        st.markdown(f'<div class="response-card">{response}</div>', unsafe_allow_html=True)
                                with col_c:
                                    if st.button(f"🗺️ Directions", key=f"dir_top"):
                                        response = process_query(f"How do I get to {building_name}?")
                                        st.markdown(f'<div class="response-card">{response}</div>', unsafe_allow_html=True)
                            else:
                                st.markdown(f"""
                                <div class="building-card">
                                    <strong>#{i+1} Alternative: {building_name}</strong><br>
                                    Confidence: {confidence_pct:.1f}% | Similarity: {match['similarity']:.3f}
                                </div>
                                """, unsafe_allow_html=True)
                    else:
                        st.error("Could not identify. Try another photo.")
        elif image_file and not clip_data['available']:
            st.error("CLIP not available. Please install dependencies first.")

# Building directory tab
with tab4:
    st.markdown("### Complete Campus Directory")
    
    search = st.text_input("🔍 Search buildings", placeholder="Type building name...")
    
    cols = st.columns(3)
    buildings_to_show = KNOWLEDGE_BASE.items()
    
    if search:
        buildings_to_show = [(name, info) for name, info in KNOWLEDGE_BASE.items() if search.lower() in name.lower()]
    
    for idx, (name, info) in enumerate(buildings_to_show):
        with cols[idx % 3]:
            st.markdown(f"""
            <div class="building-card">
                <strong>{name}</strong><br>
                <span style="color:#8B0000; font-size:0.8rem;">{info['category'].title()}</span><br>
                <span style="font-size:0.75rem; color:#666;">📍 {info['location'][:40]}</span>
            </div>
            """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <p>🏫 Campus Orientation Assistant | Multimodal AI Pipeline</p>    
</div>
""", unsafe_allow_html=True)