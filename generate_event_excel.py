import pandas as pd
import random

# Event types and Indian locations
event_types = [
    "Wedding", "Engagement Ceremony", "Birthday Party", "Anniversary Celebration", "Baby Shower",
    "College Fest", "Corporate Seminar", "Business Conference", "Product Launch", "Music Concert",
    "Festival Celebration", "Cultural Program", "Farewell Party", "Sports Tournament", "Charity Event",
    "Award Ceremony", "Food Festival", "Startup Meetup", "Workshop", "Photography Exhibition",
    "Dance Competition", "Fashion Show", "Religious Function", "Family Get-Together", "Art Exhibition",
    "DJ Night", "Hackathon", "Coding Competition", "Reels Contest", "College Farewell", "Pet Show"
]

locations = [
    "Mumbai, Maharashtra, India", "Delhi, Delhi, India", "Hyderabad, Telangana, India",
    "Bengaluru, Karnataka, India", "Chennai, Tamil Nadu, India", "Pune, Maharashtra, India",
    "Kolkata, West Bengal, India", "Ahmedabad, Gujarat, India", "Jaipur, Rajasthan, India",
    "Lucknow, Uttar Pradesh, India", "Chandigarh, Punjab, India", "Coimbatore, Tamil Nadu, India",
    "Indore, Madhya Pradesh, India", "Nagpur, Maharashtra, India", "Surat, Gujarat, India",
    "Bhopal, Madhya Pradesh, India", "Patna, Bihar, India", "Kochi, Kerala, India",
    "Visakhapatnam, Andhra Pradesh, India", "Vijayawada, Andhra Pradesh, India",
    "Madurai, Tamil Nadu, India", "Mysuru, Karnataka, India", "Tirupati, Andhra Pradesh, India",
    "Trivandrum, Kerala, India", "Noida, Uttar Pradesh, India"
]

positive_fb = [
    "Excellent decoration and well managed.",
    "Amazing experience, loved every moment!",
    "Superb event organization and coordination.",
    "Everything was perfect and on time.",
    "Great atmosphere and professional service."
]
neutral_fb = [
    "Good event but can be improved.",
    "Average experience overall.",
    "Nice arrangements, nothing special.",
    "Fairly organized event.",
    "It went okay, could be better."
]
negative_fb = [
    "Poor sound quality and late start.",
    "Food was bad and mismanaged.",
    "Decoration and service were disappointing.",
    "Event started late, not satisfied.",
    "Crowd management was poor."
]

records = []

for _ in range(500):
    event = random.choice(event_types)
    loc = random.choice(locations)
    guests = random.randint(30, 2000)
    budget = random.randint(10000, 1000000)
    attendance = random.randint(int(guests * 0.7), int(guests * 0.99))
    
    # Estimated cost ≤ budget (±5%)
    estimated_cost = int(budget * random.uniform(0.92, 1.0))
    
    # Random feedback
    feedback_type = random.choices(["positive", "neutral", "negative"], weights=[0.5, 0.3, 0.2])[0]
    if feedback_type == "positive":
        feedback = random.choice(positive_fb)
    elif feedback_type == "neutral":
        feedback = random.choice(neutral_fb)
    else:
        feedback = random.choice(negative_fb)
    
    records.append([event, loc, guests, budget, attendance, estimated_cost, feedback])

df = pd.DataFrame(records, columns=[
    "event_type", "location", "Invited_guest", "budget", "attendance", "estimated_cost", "feedback"
])

df.to_excel("event_data.xlsx", index=False)
print("✅ Excel file 'event_data.xlsx' created successfully with", len(df), "rows.")
