import streamlit as st
import requests
import json
from datetime import datetime
import pandas as pd
import time

# Page configuration
st.set_page_config(
    page_title="Emergency Response Chatbot | Chatbot de Respuesta a Emergencias",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS with multilingual support
st.markdown("""
<style>
    .emergency-header {
        background-color: #ff4444;
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin-bottom: 20px;
    }
    .user-message {
        background-color: #e3f2fd;
        padding: 10px;
        border-radius: 10px;
        margin: 5px 0;
        border-left: 5px solid #2196f3;
    }
    .bot-message {
        background-color: #f5f5f5;
        padding: 10px;
        border-radius: 10px;
        margin: 5px 0;
        border-left: 5px solid #4caf50;
    }
    .emergency-alert {
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        padding: 15px;
        border-radius: 10px;
        animation: pulse 2s infinite;
    }
    .language-button {
        margin: 5px;
        padding: 5px 10px;
        border-radius: 5px;
        border: 1px solid #ccc;
        background-color: white;
        cursor: pointer;
    }
    .language-button.active {
        background-color: #2196f3;
        color: white;
        border-color: #2196f3;
    }
    @keyframes pulse {
        0% { opacity: 1; }
        50% { opacity: 0.8; }
        100% { opacity: 1; }
    }
    .stButton button {
        background-color: #ff4444;
        color: white;
        border: none;
    }
</style>
""", unsafe_allow_html=True)

# Language translations
TRANSLATIONS = {
    "en": {
        "title": "🚨 Emergency Response Chatbot",
        "subtitle": "24/7 AI-powered emergency assistance system",
        "quick_actions": "🚨 Quick Emergency Actions",
        "your_location": "📍 Your Location",
        "enter_location": "Enter your location for accurate assistance:",
        "share_location": "Share Location with Emergency Services",
        "emergency_contacts": "📞 Emergency Contacts",
        "general_emergency": "General Emergency",
        "poison_control": "Poison Control",
        "suicide_prevention": "Suicide Prevention",
        "disaster_distress": "Disaster Distress",
        "type_message": "Type your emergency message:",
        "placeholder": "Describe your emergency situation...",
        "send": "Send",
        "emergency_info": "📋 Emergency Preparedness Information",
        "procedures": "🧭 Procedures",
        "first_aid": "🏥 First Aid",
        "emergency_kit": "📦 Emergency Kit",
        "resources": "📱 Resources",
        "earthquake": "Earthquake:",
        "earthquake_instructions": "- Drop, Cover, Hold On\n- Stay indoors\n- Avoid windows\n- Check for gas leaks",
        "fire": "Fire:",
        "fire_instructions": "- Get out immediately\n- Use stairs, not elevators\n- Stop, Drop, and Roll\n- Call 911 from safe location",
        "flood": "Flood:",
        "flood_instructions": "- Move to higher ground\n- Avoid flood waters\n- Turn off electricity\n- Evacuate if advised",
        "medical": "Medical:",
        "medical_instructions": "- Check responsiveness\n- Call emergency services\n- Don't move injured person\n- Provide CPR if trained",
        "first_aid_title": "### Basic First Aid Procedures",
        "cpr_title": "**CPR (Adults):**",
        "cpr_instructions": "1. Check responsiveness\n2. Call 911\n3. 30 chest compressions (2 inches deep)\n4. 2 rescue breaths\n5. Continue until help arrives",
        "bleeding_title": "**Bleeding Control:**",
        "bleeding_instructions": "1. Apply direct pressure\n2. Use clean cloth\n3. Elevate wound if possible\n4. Don't remove embedded objects",
        "burns_title": "**Burns:**",
        "burns_instructions": "1. Cool with running water\n2. Don't use ice\n3. Cover with sterile dressing\n4. Seek medical help for severe burns",
        "emergency_kit_title": "### Emergency Kit Checklist",
        "essentials": "**Essentials:**",
        "essentials_items": "- Water (1 gallon per person per day)\n- Non-perishable food (3-day supply)\n- First aid kit\n- Flashlight with batteries\n- Battery-powered radio",
        "documents": "**Documents:**",
        "documents_items": "- Copies of important documents\n- Emergency contact list\n- Local maps",
        "additional_items": "**Additional Items:**",
        "additional_items_list": "- Prescription medications\n- Multi-tool\n- Sanitation supplies\n- Cash in small bills\n- Emergency blankets",
        "resources_title": "### Emergency Resources",
        "government_agencies": "**Government Agencies:**",
        "weather_alerts": "**Weather Alerts:**",
        "disclaimer": "⚠️ **Disclaimer:** This is an AI assistant for emergency guidance. For life-threatening emergencies, call 911 immediately.",
        "system_version": "Emergency Response System v1.0",
        "processing": "Processing emergency...",
        "analyzing": "Analyzing emergency...",
        "connection_error": "Error connecting to emergency services. Please try again.",
        "server_error": "Connection error. Ensure RASA server is running on port 5005.",
        "location_set": "Location set: {}",
        "quick_buttons": {
            "medical": "🏥 Medical Emergency",
            "fire": "🔥 Fire Emergency",
            "flood": "🌊 Flood Emergency",
            "earthquake": "🔄 Earthquake",
            "general": "⚠️ General Emergency"
        },
        "quick_messages": {
            "medical": "Medical emergency, need immediate help",
            "fire": "Fire emergency, building on fire",
            "flood": "Flood emergency, water rising",
            "earthquake": "Earthquake just occurred",
            "general": "Emergency situation, need assistance"
        }
    },
    "es": {
        "title": "🚨 Chatbot de Respuesta a Emergencias",
        "subtitle": "Sistema de asistencia de emergencia con IA 24/7",
        "quick_actions": "🚨 Acciones Rápidas de Emergencia",
        "your_location": "📍 Tu Ubicación",
        "enter_location": "Ingresa tu ubicación para asistencia precisa:",
        "share_location": "Compartir Ubicación con Servicios de Emergencia",
        "emergency_contacts": "📞 Contactos de Emergencia",
        "general_emergency": "Emergencia General",
        "poison_control": "Control de Envenenamiento",
        "suicide_prevention": "Prevención del Suicidio",
        "disaster_distress": "Angustia por Desastres",
        "type_message": "Escribe tu mensaje de emergencia:",
        "placeholder": "Describe tu situación de emergencia...",
        "send": "Enviar",
        "emergency_info": "📋 Información de Preparación para Emergencias",
        "procedures": "🧭 Procedimientos",
        "first_aid": "🏥 Primeros Auxilios",
        "emergency_kit": "📦 Kit de Emergencia",
        "resources": "📱 Recursos",
        "earthquake": "Terremoto:",
        "earthquake_instructions": "- Agáchate, Cúbrete, Sujétate\n- Permanece en interiores\n- Evita ventanas\n- Verifica fugas de gas",
        "fire": "Incendio:",
        "fire_instructions": "- Sal inmediatamente\n- Usa escaleras, no ascensores\n- Detente, Tírate al suelo y Rueda\n- Llama al 911 desde un lugar seguro",
        "flood": "Inundación:",
        "flood_instructions": "- Muévete a terreno más alto\n- Evita aguas de inundación\n- Apaga la electricidad\n- Evacúa si se aconseja",
        "medical": "Médica:",
        "medical_instructions": "- Verifica capacidad de respuesta\n- Llama a servicios de emergencia\n- No muevas a la persona lesionada\n- Proporciona RCP si estás capacitado",
        "first_aid_title": "### Procedimientos Básicos de Primeros Auxilios",
        "cpr_title": "**RCP (Adultos):**",
        "cpr_instructions": "1. Verifica capacidad de respuesta\n2. Llama al 911\n3. 30 compresiones torácicas (2 pulgadas de profundidad)\n4. 2 respiraciones de rescate\n5. Continúa hasta que llegue la ayuda",
        "bleeding_title": "**Control de Sangrado:**",
        "bleeding_instructions": "1. Aplica presión directa\n2. Usa un paño limpio\n3. Eleva la herida si es posible\n4. No remuevas objetos incrustados",
        "burns_title": "**Quemaduras:**",
        "burns_instructions": "1. Enfría con agua corriente\n2. No uses hielo\n3. Cubre con vendaje estéril\n4. Busca ayuda médica para quemaduras graves",
        "emergency_kit_title": "### Lista de Verificación del Kit de Emergencia",
        "essentials": "**Esenciales:**",
        "essentials_items": "- Agua (1 galón por persona por día)\n- Alimentos no perecederos (suministro para 3 días)\n- Kit de primeros auxilios\n- Linterna con pilas\n- Radio a pilas",
        "documents": "**Documentos:**",
        "documents_items": "- Copias de documentos importantes\n- Lista de contactos de emergencia\n- Mapas locales",
        "additional_items": "**Artículos Adicionales:**",
        "additional_items_list": "- Medicamentos recetados\n- Herramienta múltiple\n- Suministros de saneamiento\n- Efectivo en billetes pequeños\n- Mantas de emergencia",
        "resources_title": "### Recursos de Emergencia",
        "government_agencies": "**Agencias Gubernamentales:**",
        "weather_alerts": "**Alertas Meteorológicas:**",
        "disclaimer": "⚠️ **Descargo de Responsabilidad:** Este es un asistente de IA para orientación de emergencia. Para emergencias que amenazan la vida, llama al 911 inmediatamente.",
        "system_version": "Sistema de Respuesta a Emergencias v1.0",
        "processing": "Procesando emergencia...",
        "analyzing": "Analizando emergencia...",
        "connection_error": "Error al conectar con servicios de emergencia. Por favor, inténtalo de nuevo.",
        "server_error": "Error de conexión. Asegúrate de que el servidor RASA esté ejecutándose en el puerto 5005.",
        "location_set": "Ubicación establecida: {}",
        "quick_buttons": {
            "medical": "🏥 Emergencia Médica",
            "fire": "🔥 Emergencia por Incendio",
            "flood": "🌊 Emergencia por Inundación",
            "earthquake": "🔄 Terremoto",
            "general": "⚠️ Emergencia General"
        },
        "quick_messages": {
            "medical": "Emergencia médica, necesito ayuda inmediata",
            "fire": "Emergencia de incendio, el edificio está en llamas",
            "flood": "Emergencia por inundación, el agua está subiendo",
            "earthquake": "Acaba de ocurrir un terremoto",
            "general": "Situación de emergencia, necesito asistencia"
        }
    }
}

class EmergencyChatbot:
    def __init__(self):
        self.rasa_url = "http://localhost:5005/webhooks/rest/webhook"
        self.session_id = "user_" + str(hash(datetime.now().timestamp()))[:8]
        
    def send_message(self, message):
        """Send message to RASA backend"""
        payload = {
            "sender": self.session_id,
            "message": message
        }
        
        try:
            response = requests.post(
                self.rasa_url,
                json=payload,
                timeout=10
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                return [{"text": self.get_translation("connection_error")}]
                
        except requests.exceptions.RequestException:
            return [{"text": self.get_translation("server_error")}]
    
    def get_translation(self, key):
        """Get translation for current language"""
        lang = st.session_state.get('language', 'en')
        return TRANSLATIONS[lang].get(key, key)

def main():
    # Initialize session state
    if 'language' not in st.session_state:
        st.session_state.language = 'en'
    
    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = EmergencyChatbot()
    
    # Initialize chat history with language-specific welcome
    if 'messages' not in st.session_state:
        welcome_message = "🚨 **Emergency Response System Activated**\n\nI'm here to help during emergencies. Please describe your situation (earthquake, fire, flood, medical, etc.)."
        if st.session_state.language == 'es':
            welcome_message = "🚨 **Sistema de Respuesta a Emergencias Activado**\n\nEstoy aquí para ayudar durante emergencias. Por favor describe tu situación (terremoto, incendio, inundación, médica, etc.)."
        
        st.session_state.messages = [
            {"role": "assistant", "content": welcome_message}
        ]
    
    # Language selector in sidebar
    st.sidebar.title("🌐 Language / Idioma")
    col1, col2 = st.sidebar.columns(2)
    
    with col1:
        if st.button("English", key="lang_en"):
            st.session_state.language = 'en'
            # Update welcome message
            st.session_state.messages = [
                {"role": "assistant", "content": "🚨 **Emergency Response System Activated**\n\nI'm here to help during emergencies. Please describe your situation (earthquake, fire, flood, medical, etc.)."}
            ]
            st.rerun()
    
    with col2:
        if st.button("🇪🇸 Español", key="lang_es"):
            st.session_state.language = 'es'
            # Update welcome message
            st.session_state.messages = [
                {"role": "assistant", "content": "🚨 **Sistema de Respuesta a Emergencias Activado**\n\nEstoy aquí para ayudar durante emergencias. Por favor describe tu situación (terremoto, incendio, inundación, médica, etc.)."}
            ]
            st.rerun()
    
    # Get translations for current language
    t = TRANSLATIONS[st.session_state.language]
    
    # Emergency Quick Actions
    st.sidebar.title(t["quick_actions"])
    
    emergency_types = {
        t["quick_buttons"]["medical"]: t["quick_messages"]["medical"],
        t["quick_buttons"]["fire"]: t["quick_messages"]["fire"],
        t["quick_buttons"]["flood"]: t["quick_messages"]["flood"],
        t["quick_buttons"]["earthquake"]: t["quick_messages"]["earthquake"],
        t["quick_buttons"]["general"]: t["quick_messages"]["general"]
    }
    
    for label, message in emergency_types.items():
        if st.sidebar.button(label, key=f"quick_{label}"):
            st.session_state.messages.append({"role": "user", "content": message})
            with st.spinner(t["processing"]):
                response = st.session_state.chatbot.send_message(message)
                for resp in response:
                    st.session_state.messages.append({"role": "assistant", "content": resp.get("text", "")})
    
    # Location Input
    st.sidebar.markdown("---")
    st.sidebar.subheader(t["your_location"])
    user_location = st.sidebar.text_input(t["enter_location"], key="location_input")
    
    if user_location:
        st.sidebar.success(t["location_set"].format(user_location))
        if st.sidebar.button(t["share_location"], key="share_location"):
            location_message = f"My location is {user_location}" if st.session_state.language == 'en' else f"Mi ubicación es {user_location}"
            st.session_state.messages.append({"role": "user", "content": location_message})
            response = st.session_state.chatbot.send_message(location_message)
            for resp in response:
                st.session_state.messages.append({"role": "assistant", "content": resp.get("text", "")})
    
    # Emergency Resources
    st.sidebar.markdown("---")
    st.sidebar.subheader(t["emergency_contacts"])
    
    if st.session_state.language == 'en':
        st.sidebar.markdown("""
        - **General Emergency**: 911
        - **Poison Control**: 1-800-222-1222
        - **Suicide Prevention**: 988
        - **Disaster Distress**: 1-800-985-5990
        """)
    else:
        st.sidebar.markdown("""
        - **Emergencia General**: 911
        - **Control de Envenenamiento**: 1-800-222-1222
        - **Prevención del Suicidio**: 988
        - **Angustia por Desastres**: 1-800-985-5990
        """)
    
    # Main Chat Interface
    st.markdown(f"""
    <div class="emergency-header">
        <h1 style="margin:0;">{t["title"]}</h1>
        <p style="margin:0;">{t["subtitle"]}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Display current language
    current_lang = "English" if st.session_state.language == 'en' else "Español"
    st.caption(f"🌐 Current Language / Idioma Actual: {current_lang}")
    
    # Chat container
    chat_container = st.container()
    
    with chat_container:
        # Display chat messages
        for message in st.session_state.messages:
            if message["role"] == "user":
                st.markdown(f"""
                <div class="user-message">
                    👤 <b>{'You' if st.session_state.language == 'en' else 'Tú'}:</b> {message["content"]}
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="bot-message">
                    🤖 <b>{'Emergency Bot' if st.session_state.language == 'en' else 'Bot de Emergencia'}:</b> {message["content"]}
                </div>
                """, unsafe_allow_html=True)
    
    # Chat input
    st.markdown("---")
    col1, col2 = st.columns([6, 1])
    
    with col1:
        user_input = st.text_input(
            t["type_message"],
            placeholder=t["placeholder"],
            key="user_input",
            label_visibility="collapsed"
        )
    
    with col2:
        send_button = st.button(t["send"], type="primary", key="send_button")
    
    # Handle user input
    if send_button and user_input:
        # Add user message to chat
        st.session_state.messages.append({"role": "user", "content": user_input})
        
        # Get bot response
        with st.spinner(t["analyzing"]):
            response = st.session_state.chatbot.send_message(user_input)
            
            # Add bot responses to chat
            for resp in response:
                st.session_state.messages.append({"role": "assistant", "content": resp.get("text", "")})
        
        # Rerun to update display
        st.rerun()
    
    # Emergency Instructions Panel
    st.markdown("---")
    st.subheader(t["emergency_info"])
    
    tab1, tab2, tab3, tab4 = st.tabs([
        t["procedures"],
        t["first_aid"],
        t["emergency_kit"],
        t["resources"]
    ])
    
    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"**{t['earthquake']}**")
            st.markdown(t["earthquake_instructions"])
            
            st.markdown(f"**{t['fire']}**")
            st.markdown(t["fire_instructions"])
        
        with col2:
            st.markdown(f"**{t['flood']}**")
            st.markdown(t["flood_instructions"])
            
            st.markdown(f"**{t['medical']}**")
            st.markdown(t["medical_instructions"])
    
    with tab2:
        st.markdown(t["first_aid_title"])
        st.markdown("")
        st.markdown(t["cpr_title"])
        st.markdown(t["cpr_instructions"])
        st.markdown("")
        st.markdown(t["bleeding_title"])
        st.markdown(t["bleeding_instructions"])
        st.markdown("")
        st.markdown(t["burns_title"])
        st.markdown(t["burns_instructions"])
    
    with tab3:
        st.markdown(t["emergency_kit_title"])
        st.markdown("")
        st.markdown(t["essentials"])
        st.markdown(t["essentials_items"])
        st.markdown("")
        st.markdown(t["documents"])
        st.markdown(t["documents_items"])
        st.markdown("")
        st.markdown(t["additional_items"])
        st.markdown(t["additional_items_list"])
    
    with tab4:
        st.markdown(t["resources_title"])
        st.markdown("")
        
        if st.session_state.language == 'en':
            st.markdown(t["government_agencies"])
            st.markdown("""
            - [FEMA](https://www.fema.gov)
            - [Red Cross](https://www.redcross.org)
            - [CDC Emergency Preparedness](https://www.cdc.gov/preparedness)
            """)
            
            st.markdown(t["weather_alerts"])
            st.markdown("""
            - [National Weather Service](https://www.weather.gov)
            - [Weather Alerts](https://www.weather.gov/alerts)
            """)
        else:
            st.markdown(t["government_agencies"])
            st.markdown("""
            - [FEMA](https://www.fema.gov/es)
            - [Cruz Roja](https://www.redcross.org/es)
            - [CDC Preparación para Emergencias](https://www.cdc.gov/preparedness/es/index.html)
            """)
            
            st.markdown(t["weather_alerts"])
            st.markdown("""
            - [Servicio Meteorológico Nacional](https://www.weather.gov)
            - [Alertas Meteorológicas](https://www.weather.gov/alerts)
            """)
    
    # Footer
    st.markdown("---")
    st.markdown(f"""
    <div style="text-align: center; color: #666;">
        <p>{t["disclaimer"]}</p>
        <p>{t["system_version"]}</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()