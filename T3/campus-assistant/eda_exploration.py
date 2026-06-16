# eda_exploration.py - Exploratory Data Analysis for Campus Assistant Dataset
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import os
from collections import Counter
import librosa
import wave
import glob

# Set style for better-looking plots
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("Reds_r")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 12

# Create results directory for EDA
Path("results/eda").mkdir(parents=True, exist_ok=True)
Path("results/eda/figures").mkdir(parents=True, exist_ok=True)

print("=" * 60)
print("📊 EXPLORATORY DATA ANALYSIS (EDA)")
print("=" * 60)

# ============================================
# 1. KNOWLEDGE BASE ANALYSIS
# ============================================
print("\n📚 1. Analyzing Knowledge Base...")

# Define knowledge base (using the same from app.py)
KNOWLEDGE_BASE = {
    "Old Drummond Library": {
        "category": "library",
        "description": "Historic library with 24/7 study spaces, silent reading rooms, and computer access.",
        "location": "Central Campus, near Main Quad",
        "hours": "Mon-Fri: 8am-10pm, Sat: 10am-6pm, Sun: 12pm-8pm",
        "events": ["Exam Prep Workshop", "Research Skills Seminar", "Quiet Reading Hour"]
    },
    "Health and Wellbeing Centre": {
        "category": "health",
        "description": "Medical center offering GP services, mental health support, and wellness programs.",
        "location": "North Campus, adjacent to Sports Complex",
        "hours": "Mon-Fri: 9am-5:30pm, Sat: 10am-2pm, Sun: Closed",
        "events": ["Yoga for Stress Relief", "Mental Health First Aid", "Wellness Workshop"]
    },
    "Building NINE": {
        "category": "academic",
        "description": "Modern lecture hall complex with 12 seminar rooms and 3 lecture theatres.",
        "location": "East Campus, near Engineering Quad",
        "hours": "Mon-Fri: 7am-9pm, Sat: 8am-6pm, Sun: 9am-5pm",
        "events": ["Engineering Guest Lecture", "Study Skills Workshop"]
    },
    "Institute for Academic Development (IAD)": {
        "category": "academic",
        "description": "Academic support center offering writing workshops and research training.",
        "location": "West Campus, Level 3, Humanities Building",
        "hours": "Mon-Fri: 9am-7pm, Sat: 10am-4pm, Sun: Closed",
        "events": ["PhD Writing Retreat", "Research Methods Workshop", "Academic Writing Clinic"]
    },
    "Pleasance Theatre": {
        "category": "entertainment",
        "description": "Performance venue hosting student theatre productions and concerts.",
        "location": "Pleasance Square, Entertainment District",
        "hours": "Mon-Fri: 10am-10pm, Sat-Sun: 12pm-10pm",
        "events": ["Student Drama Festival", "Comedy Night", "Film Screening"]
    },
    "Adam House": {
        "category": "academic",
        "description": "Business school building with lecture theatres and group study rooms.",
        "location": "Central Campus, adjacent to Business School",
        "hours": "Mon-Fri: 8am-8pm, Sat: 9am-5pm, Sun: Closed",
        "events": ["MBA Information Session", "Networking Breakfast", "Entrepreneurship Panel"]
    },
    "Crew Laboratory": {
        "category": "research",
        "description": "Research facility specializing in robotics, AI, and computer vision.",
        "location": "East Campus, Innovation District",
        "hours": "Mon-Fri: 9am-6pm, Sat: 10am-3pm, Sun: Closed",
        "events": ["Robotics Demo Day", "AI Research Seminar"]
    },
    "Bridge House": {
        "category": "administrative",
        "description": "Student services center handling registrations, fee payments, and visa support.",
        "location": "South Campus, near River Bridge",
        "hours": "Mon-Fri: 9am-5pm, Sat-Sun: Closed",
        "events": ["Welcome Talk", "International Student Support Session"]
    },
    "The Scholar Hotel": {
        "category": "accommodation",
        "description": "On-campus hotel for visiting academics and conference attendees.",
        "location": "West Campus, near Conference Centre",
        "hours": "24/7",
        "events": ["Academic Reception", "Guest Lecture Series"]
    },
    "Chrystal Macmillan Building": {
        "category": "academic",
        "description": "Social sciences building with lecture halls and student common room.",
        "location": "North Campus, George Square",
        "hours": "Mon-Fri: 8:30am-7pm, Sat: 9am-4pm, Sun: Closed",
        "events": ["Sociology Seminar", "Politics Debate", "Student Social"]
    },
    "John Murray Building": {
        "category": "academic",
        "description": "Engineering and physical sciences building with labs and workshops.",
        "location": "East Campus, Engineering Precinct",
        "hours": "Mon-Fri: 8am-8pm, Sat: 9am-5pm, Sun: Closed",
        "events": ["Physics Colloquium", "Engineering Showcase", "Academic Seminar"]
    },
    "Basket Ball Court": {
        "category": "sports",
        "description": "Outdoor basketball courts with floodlights for evening play.",
        "location": "Sports Precinct, behind Gym",
        "hours": "Mon-Fri: 8am-10pm, Sat-Sun: 9am-8pm",
        "events": ["Pickup Basketball", "Inter-College Tournament"]
    },
    "Newconference Hall": {
        "category": "events",
        "description": "Modern conference venue with multiple halls and breakout rooms.",
        "location": "South Campus, Conference District",
        "hours": "Mon-Fri: 8am-10pm, Sat-Sun: 9am-8pm",
        "events": ["Annual Research Conference", "Innovation Summit", "Career Fair"]
    },
    "Alrick Building": {
        "category": "administrative",
        "description": "University administration and registrar's office.",
        "location": "Central Campus, Old College",
        "hours": "Mon-Fri: 10am-4pm, Sat-Sun: Closed",
        "events": []
    },
    "Student Union Building": {
        "category": "social",
        "description": "Hub of student life with cafes, bars, and study spaces.",
        "location": "Central Campus, Main Square",
        "hours": "Mon-Fri: 8am-11pm, Sat: 10am-10pm, Sun: 10am-8pm",
        "events": ["Welcome Party", "Society Fair"]
    }
}

# Convert to DataFrame
df_buildings = pd.DataFrame([
    {
        "Building": name,
        "Category": info["category"],
        "Location": info["location"].split(",")[0] if "," in info["location"] else info["location"],
        "Has_Events": len(info.get("events", [])) > 0,
        "Event_Count": len(info.get("events", [])),
        "Weekend_Hours": "Open" if "Sat" in info.get("hours", "") else "Closed"
    }
    for name, info in KNOWLEDGE_BASE.items()
])

# Plot 1: Building Categories Distribution
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Pie chart
category_counts = df_buildings['Category'].value_counts()
colors = ['#8B0000', '#CD5C5C', '#E9967A', '#B22222', '#A52A2A', '#800000']
axes[0].pie(category_counts.values, labels=category_counts.index, autopct='%1.1f%%', 
            colors=colors[:len(category_counts)], explode=[0.05]*len(category_counts))
axes[0].set_title('Building Categories Distribution', fontsize=14, fontweight='bold')

# Bar chart
bars = axes[1].bar(category_counts.index, category_counts.values, color=colors[:len(category_counts)])
axes[1].set_xlabel('Category')
axes[1].set_ylabel('Count')
axes[1].set_title('Number of Buildings by Category', fontsize=14, fontweight='bold')
axes[1].tick_params(axis='x', rotation=45)
for bar, count in zip(bars, category_counts.values):
    axes[1].annotate(f'{count}', xy=(bar.get_x() + bar.get_width()/2, bar.get_height()),
                    xytext=(0, 3), textcoords="offset points", ha='center', va='bottom')

plt.tight_layout()
plt.savefig("results/eda/figures/building_categories.png", dpi=150, bbox_inches='tight')
plt.close()
print("✅ Building categories plot saved")

# Plot 2: Events Distribution
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Events per building
event_counts = df_buildings[df_buildings['Event_Count'] > 0]['Event_Count'].value_counts().sort_index()
axes[0].bar(event_counts.index, event_counts.values, color='#8B0000', edgecolor='black')
axes[0].set_xlabel('Number of Events')
axes[0].set_ylabel('Number of Buildings')
axes[0].set_title('Events per Building Distribution', fontsize=14, fontweight='bold')
for i, (x, y) in enumerate(zip(event_counts.index, event_counts.values)):
    axes[0].annotate(str(y), xy=(x, y), ha='center', va='bottom')

# Event availability pie chart
has_events = df_buildings['Has_Events'].value_counts()
labels = ['Has Events', 'No Events']
axes[1].pie(has_events.values, labels=labels, autopct='%1.1f%%', 
            colors=['#8B0000', '#CD5C5C'], explode=(0.05, 0))
axes[1].set_title('Buildings with Events', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.savefig("results/eda/figures/events_distribution.png", dpi=150, bbox_inches='tight')
plt.close()
print("✅ Events distribution plot saved")

# ============================================
# 2. AUDIO DATA ANALYSIS
# ============================================
print("\n🎤 2. Analyzing Audio Files...")

# Audio queries data
audio_queries = [
    {"file": "query_01_find_location.mp3", "intent": "find_location", "duration_sec": 3.2},
    {"file": "query_02_find_location.mp3", "intent": "find_location", "duration_sec": 2.8},
    {"file": "query_03_find_location.mp3", "intent": "find_location", "duration_sec": 3.5},
    {"file": "query_04_find_location.mp3", "intent": "find_location", "duration_sec": 2.9},
    {"file": "query_05_ask_hours.mp3", "intent": "ask_hours", "duration_sec": 3.1},
    {"file": "query_06_ask_hours.mp3", "intent": "ask_hours", "duration_sec": 3.4},
    {"file": "query_07_ask_hours.mp3", "intent": "ask_hours", "duration_sec": 2.7},
    {"file": "query_08_ask_hours.mp3", "intent": "ask_hours", "duration_sec": 3.0},
    {"file": "query_09_ask_events.mp3", "intent": "ask_events", "duration_sec": 3.6},
    {"file": "query_10_ask_events.mp3", "intent": "ask_events", "duration_sec": 3.3},
    {"file": "query_11_ask_events.mp3", "intent": "ask_events", "duration_sec": 2.9},
    {"file": "query_12_ask_events.mp3", "intent": "ask_events", "duration_sec": 3.2},
    {"file": "query_13_directions.mp3", "intent": "request_directions", "duration_sec": 4.1},
    {"file": "query_14_directions.mp3", "intent": "request_directions", "duration_sec": 3.8},
    {"file": "query_15_directions.mp3", "intent": "request_directions", "duration_sec": 3.9},
    {"file": "query_16_directions.mp3", "intent": "request_directions", "duration_sec": 3.7},
]

df_audio = pd.DataFrame(audio_queries)

# Plot 3: Audio queries by intent
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Count by intent
intent_counts = df_audio['intent'].value_counts()
bars = axes[0].bar(intent_counts.index, intent_counts.values, color=['#8B0000', '#CD5C5C', '#E9967A', '#B22222'])
axes[0].set_xlabel('Intent Type')
axes[0].set_ylabel('Number of Queries')
axes[0].set_title('Audio Queries by Intent', fontsize=14, fontweight='bold')
axes[0].tick_params(axis='x', rotation=45)
for bar, count in zip(bars, intent_counts.values):
    axes[0].annotate(f'{count}', xy=(bar.get_x() + bar.get_width()/2, bar.get_height()),
                    xytext=(0, 3), textcoords="offset points", ha='center', va='bottom')

# Duration by intent
intent_order = ['find_location', 'ask_hours', 'ask_events', 'request_directions']
colors_by_intent = ['#8B0000', '#CD5C5C', '#E9967A', '#B22222']
positions = range(len(intent_order))
avg_durations = [df_audio[df_audio['intent'] == i]['duration_sec'].mean() for i in intent_order]
bars = axes[1].bar(positions, avg_durations, color=colors_by_intent)
axes[1].set_xlabel('Intent Type')
axes[1].set_ylabel('Average Duration (seconds)')
axes[1].set_title('Average Audio Duration by Intent', fontsize=14, fontweight='bold')
axes[1].set_xticks(positions)
axes[1].set_xticklabels(intent_order, rotation=45)
for bar, duration in zip(bars, avg_durations):
    axes[1].annotate(f'{duration:.1f}s', xy=(bar.get_x() + bar.get_width()/2, bar.get_height()),
                    xytext=(0, 3), textcoords="offset points", ha='center', va='bottom')

plt.tight_layout()
plt.savefig("results/eda/figures/audio_analysis.png", dpi=150, bbox_inches='tight')
plt.close()
print("✅ Audio analysis plot saved")

# Plot 4: Duration distribution
fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(df_audio['duration_sec'], bins=8, color='#8B0000', edgecolor='black', alpha=0.7)
ax.axvline(df_audio['duration_sec'].mean(), color='blue', linestyle='--', linewidth=2, label=f"Mean: {df_audio['duration_sec'].mean():.1f}s")
ax.axvline(df_audio['duration_sec'].median(), color='green', linestyle='--', linewidth=2, label=f"Median: {df_audio['duration_sec'].median():.1f}s")
ax.set_xlabel('Duration (seconds)')
ax.set_ylabel('Frequency')
ax.set_title('Distribution of Audio Query Durations', fontsize=14, fontweight='bold')
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("results/eda/figures/audio_duration_distribution.png", dpi=150, bbox_inches='tight')
plt.close()
print("✅ Duration distribution plot saved")

# ============================================
# 3. TEXT ANALYSIS (Queries)
# ============================================
print("\n📝 3. Analyzing Text Queries...")

# Query texts
query_texts = [
    "Where is the Old Drummond Library? I need a place to study.",
    "Can you show me the location of the Health and Wellbeing Centre?",
    "I am looking for Building NINE. Where is it?",
    "Where can I find the Institute for Academic Development?",
    "What time does the Old Drummond Library close today?",
    "What are the opening hours of the Health and Wellbeing Centre?",
    "Is the Pleasance Theatre open on weekends?",
    "When does The Scholar Hotel reception close?",
    "What events are happening at the Pleasance Theatre this week?",
    "Are there any workshops scheduled in Adam House today?",
    "What student events are taking place in the Chrystal Macmillan Building?",
    "Is there an academic seminar at John Murray Building this afternoon?",
    "How do I get from Adam House to the Old Drummond Library?",
    "Show me the fastest route from Building NINE to Crew Laboratory.",
    "Can you give me directions to the Health and Wellbeing Centre from Bridge House?",
    "How can I walk from the Institute for Academic Development to The Scholar Hotel?"
]

# Analyze word frequencies
all_words = []
for text in query_texts:
    words = text.lower().replace('?', '').replace('.', '').replace(',', '').split()
    all_words.extend(words)

word_freq = Counter(all_words)
common_words = word_freq.most_common(15)

# Plot 5: Most common words
fig, ax = plt.subplots(figsize=(12, 6))
words, counts = zip(*common_words)
bars = ax.barh(words, counts, color='#8B0000')
ax.set_xlabel('Frequency')
ax.set_title('Top 15 Most Common Words in Queries', fontsize=14, fontweight='bold')
ax.invert_yaxis()
for bar, count in zip(bars, counts):
    ax.annotate(str(count), xy=(count, bar.get_y() + bar.get_height()/2),
                xytext=(5, 0), textcoords="offset points", ha='left', va='center')
plt.tight_layout()
plt.savefig("results/eda/figures/common_words.png", dpi=150, bbox_inches='tight')
plt.close()
print("✅ Word frequency analysis saved")

# Plot 6: Query length distribution
query_lengths = [len(text.split()) for text in query_texts]
fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(query_lengths, bins=8, color='#8B0000', edgecolor='black', alpha=0.7)
ax.axvline(np.mean(query_lengths), color='blue', linestyle='--', linewidth=2, label=f"Mean: {np.mean(query_lengths):.1f} words")
ax.axvline(np.median(query_lengths), color='green', linestyle='--', linewidth=2, label=f"Median: {np.median(query_lengths):.1f} words")
ax.set_xlabel('Number of Words')
ax.set_ylabel('Frequency')
ax.set_title('Distribution of Query Lengths', fontsize=14, fontweight='bold')
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("results/eda/figures/query_length_distribution.png", dpi=150, bbox_inches='tight')
plt.close()
print("✅ Query length distribution saved")

# ============================================
# 4. LOCATION ANALYSIS
# ============================================
print("\n📍 4. Analyzing Location Distribution...")

# Location areas
location_areas = {
    "Central Campus": ["Adam House", "Old Drummond Library", "Alrick Building", "Student Union Building"],
    "North Campus": ["Health and Wellbeing Centre", "Chrystal Macmillan Building"],
    "East Campus": ["Building NINE", "Crew Laboratory", "John Murray Building"],
    "West Campus": ["Institute for Academic Development (IAD)", "The Scholar Hotel"],
    "South Campus": ["Bridge House", "Newconference Hall"],
    "Entertainment District": ["Pleasance Theatre"],
    "Sports Precinct": ["Basket Ball Court"]
}

area_counts = {area: len(buildings) for area, buildings in location_areas.items()}

# Plot 7: Campus location distribution
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Pie chart
colors = ['#8B0000', '#CD5C5C', '#E9967A', '#B22222', '#A52A2A', '#800000', '#C0392B']
axes[0].pie(area_counts.values(), labels=area_counts.keys(), autopct='%1.1f%%', 
            colors=colors[:len(area_counts)], explode=[0.03]*len(area_counts))
axes[0].set_title('Building Distribution by Campus Area', fontsize=14, fontweight='bold')

# Bar chart
bars = axes[1].bar(area_counts.keys(), area_counts.values(), color=colors[:len(area_counts)])
axes[1].set_xlabel('Campus Area')
axes[1].set_ylabel('Number of Buildings')
axes[1].set_title('Buildings per Campus Area', fontsize=14, fontweight='bold')
axes[1].tick_params(axis='x', rotation=45)
for bar, count in zip(bars, area_counts.values()):
    axes[1].annotate(f'{count}', xy=(bar.get_x() + bar.get_width()/2, bar.get_height()),
                    xytext=(0, 3), textcoords="offset points", ha='center', va='bottom')

plt.tight_layout()
plt.savefig("results/eda/figures/location_distribution.png", dpi=150, bbox_inches='tight')
plt.close()
print("✅ Location distribution plot saved")

# ============================================
# 5. COMPREHENSIVE DASHBOARD
# ============================================
print("\n📊 5. Creating Comprehensive Dashboard...")

fig = plt.figure(figsize=(16, 12))
fig.suptitle('Campus Assistant Dataset - EDA Dashboard', fontsize=16, fontweight='bold', y=0.98)

# Subplot 1: Building categories
ax1 = fig.add_subplot(3, 3, 1)
category_counts = df_buildings['Category'].value_counts()
ax1.pie(category_counts.values, labels=category_counts.index, autopct='%1.0f%%', colors=colors[:len(category_counts)])
ax1.set_title('Building Categories', fontsize=12)

# Subplot 2: Events distribution
ax2 = fig.add_subplot(3, 3, 2)
has_events = df_buildings['Has_Events'].value_counts()
ax2.pie(has_events.values, labels=['Has Events', 'No Events'], autopct='%1.0f%%', colors=['#8B0000', '#CD5C5C'])
ax2.set_title('Buildings with Events', fontsize=12)

# Subplot 3: Audio intents
ax3 = fig.add_subplot(3, 3, 3)
intent_counts = df_audio['intent'].value_counts()
ax3.bar(intent_counts.index, intent_counts.values, color=colors)
ax3.set_xlabel('Intent')
ax3.set_ylabel('Count')
ax3.set_title('Audio Queries by Intent', fontsize=12)
ax3.tick_params(axis='x', rotation=45)

# Subplot 4: Audio duration
ax4 = fig.add_subplot(3, 3, 4)
ax4.hist(df_audio['duration_sec'], bins=8, color='#8B0000', edgecolor='black', alpha=0.7)
ax4.set_xlabel('Duration (seconds)')
ax4.set_ylabel('Frequency')
ax4.set_title('Audio Duration Distribution', fontsize=12)

# Subplot 5: Query length
ax5 = fig.add_subplot(3, 3, 5)
ax5.hist(query_lengths, bins=8, color='#CD5C5C', edgecolor='black', alpha=0.7)
ax5.set_xlabel('Words per Query')
ax5.set_ylabel('Frequency')
ax5.set_title('Query Length Distribution', fontsize=12)

# Subplot 6: Top words
ax6 = fig.add_subplot(3, 3, 6)
top_words = word_freq.most_common(8)
words, counts = zip(*top_words)
ax6.barh(words, counts, color='#E9967A')
ax6.set_xlabel('Frequency')
ax6.set_title('Top 8 Common Words', fontsize=12)

# Subplot 7: Location areas
ax7 = fig.add_subplot(3, 3, 7)
ax7.bar(area_counts.keys(), area_counts.values(), color=colors[:len(area_counts)])
ax7.set_xlabel('Area')
ax7.set_ylabel('Buildings')
ax7.set_title('Buildings per Area', fontsize=12)
ax7.tick_params(axis='x', rotation=45)

# Subplot 8: Events per building
ax8 = fig.add_subplot(3, 3, 8)
event_dist = df_buildings[df_buildings['Event_Count'] > 0]['Event_Count'].value_counts().sort_index()
ax8.bar(event_dist.index, event_dist.values, color='#B22222')
ax8.set_xlabel('Number of Events')
ax8.set_ylabel('Buildings')
ax8.set_title('Events per Building', fontsize=12)

# Subplot 9: Weekend availability
ax9 = fig.add_subplot(3, 3, 9)
weekend = df_buildings['Weekend_Hours'].value_counts()
ax9.pie(weekend.values, labels=weekend.index, autopct='%1.0f%%', colors=['#8B0000', '#CD5C5C'])
ax9.set_title('Weekend Availability', fontsize=12)

plt.tight_layout()
plt.savefig("results/eda/figures/eda_dashboard.png", dpi=150, bbox_inches='tight')
plt.close()
print("✅ EDA dashboard saved")

# ============================================
# 6. GENERATE SUMMARY REPORT
# ============================================
print("\n📄 6. Generating EDA Summary Report...")

eda_report = {
    "dataset_overview": {
        "total_buildings": len(KNOWLEDGE_BASE),
        "total_categories": len(df_buildings['Category'].unique()),
        "total_audio_queries": len(df_audio),
        "total_text_queries": len(query_texts),
        "total_events": sum(df_buildings['Event_Count'])
    },
    "building_statistics": {
        "category_distribution": category_counts.to_dict(),
        "buildings_with_events": int(df_buildings['Has_Events'].sum()),
        "buildings_without_events": int((~df_buildings['Has_Events']).sum()),
        "average_events_per_building": round(df_buildings['Event_Count'].mean(), 2),
        "max_events": int(df_buildings['Event_Count'].max()),
        "campus_areas": area_counts
    },
    "audio_statistics": {
        "intent_distribution": intent_counts.to_dict(),
        "average_duration_seconds": round(df_audio['duration_sec'].mean(), 2),
        "min_duration": round(df_audio['duration_sec'].min(), 2),
        "max_duration": round(df_audio['duration_sec'].max(), 2),
        "total_audio_duration_minutes": round(df_audio['duration_sec'].sum() / 60, 2)
    },
    "text_statistics": {
        "total_unique_words": len(word_freq),
        "average_query_length_words": round(np.mean(query_lengths), 2),
        "most_common_words": dict(common_words[:10])
    },
    "insights": [
        f"Most common building category: {category_counts.index[0]} ({category_counts.values[0]} buildings)",
        f"Most queries are {intent_counts.index[0]} type ({intent_counts.values[0]} queries)",
        f"Average audio duration: {round(df_audio['duration_sec'].mean(), 1)} seconds",
        f"{int((~df_buildings['Has_Events']).sum() / len(df_buildings) * 100)}% of buildings have no scheduled events",
        f"Most common word in queries: '{common_words[0][0]}' ({common_words[0][1]} occurrences)",
        f"Central Campus has the most buildings ({area_counts['Central Campus']})"
    ]
}

# Save report
with open("results/eda/eda_summary_report.json", "w") as f:
    json.dump(eda_report, f, indent=2)

print("\n" + "=" * 60)
print("✅ EDA COMPLETE!")
print("=" * 60)
print("\n📁 Results saved to: results/eda/")
print("\n📊 Generated Files:")
print("  - figures/building_categories.png")
print("  - figures/events_distribution.png")
print("  - figures/audio_analysis.png")
print("  - figures/audio_duration_distribution.png")
print("  - figures/common_words.png")
print("  - figures/query_length_distribution.png")
print("  - figures/location_distribution.png")
print("  - figures/eda_dashboard.png")
print("  - eda_summary_report.json")
print("\n" + "=" * 60)

# Print insights
print("\n💡 KEY INSIGHTS:")
print("-" * 40)
for insight in eda_report['insights']:
    print(f"  • {insight}")
print("=" * 60)