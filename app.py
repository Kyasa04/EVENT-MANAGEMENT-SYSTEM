from flask import Flask, render_template, request, redirect, url_for, session
import random

app = Flask(__name__)
app.secret_key = "secret123"

# Temporary in-memory storage
users = {}
event_history = {}


# ------------------- HOME -------------------
@app.route('/')
def home():
    return render_template('index.html')


# ------------------- SIGNUP -------------------
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        confirm = request.form['confirm']

        if password != confirm:
            return "Passwords do not match!"

        if email in users:
            return "User already exists! Please login."

        users[email] = {"name": name, "password": password}
        event_history[email] = []
        return redirect(url_for('login'))

    return render_template('signup.html')


# ------------------- LOGIN -------------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    message = None

    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = users.get(email)

        if user:
            if user["password"] == password:
                session['user'] = {"email": email, "name": user['name']}
                return redirect(url_for('predict'))
            else:
                message = "❌ Wrong password. Please try again."
        else:
            message = "⚠️ User not found. Please sign up first."

    return render_template('login.html', message=message)


# ------------------- LOGOUT -------------------
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('home'))


# ------------------- EVENT PREDICTION -------------------
@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if 'user' not in session:
        return redirect(url_for('login'))

    user_email = session['user']['email']
    user_name = users[user_email]['name']  # ✅ Always get latest name

    if request.method == 'POST':
        event_type = request.form['event_type']
        location = request.form['location']
        guests = int(request.form['guests'])
        budget = float(request.form['budget'])

        predicted_cost = round(budget * random.uniform(0.9, 1.1), 2)
        predicted_attendance = int(guests * random.uniform(0.85, 0.95))

        event = {
            "event_type": event_type,
            "location": location,
            "guests": guests,
            "budget": budget,
            "predicted_cost": predicted_cost,
            "predicted_attendance": predicted_attendance
        }
        event_history[user_email].append(event)

        plan = f"""
        <b>Event Type:</b> {event_type}<br>
        <b>Location:</b> {location}<br>
        <b>Suggested Plan:</b><br>
        - Book a medium-sized venue near {location}.<br>
        - Arrange catering for {guests} people.<br>
        - Use AI tools to optimize guest management and promotions.<br>
        - Focus on audience engagement through interactive sessions.<br>
        """

        return render_template(
            'result.html',
            user=users[user_email]['name'],  # ✅ latest name
            event_type=event_type,
            predicted_cost=predicted_cost,
            predicted_attendance=predicted_attendance,
            plan=plan
        )

    return render_template('predict.html', user=user_name)


# ------------------- PROFILE PAGE -------------------
@app.route('/profile')
def profile():
    if 'user' not in session:
        return redirect(url_for('login'))

    user_email = session['user']['email']
    user_name = users[user_email]['name']
    events = event_history.get(user_email, [])

    return render_template('profile.html', user_name=user_name, events=events)


# ------------------- EDIT PROFILE PAGE -------------------
@app.route('/edit_profile', methods=['GET', 'POST'])
def edit_profile():
    if 'user' not in session:
        return redirect(url_for('login'))

    user_email = session['user']['email']
    user_name = session['user']['name']

    if request.method == 'POST':
        new_name = request.form.get('name')
        new_password = request.form.get('new_password')
        confirm_password = request.form.get('confirm_password')

        message = ""

        if new_name.strip() != "":
            users[user_email]['name'] = new_name
            session['user']['name'] = new_name
            message += "✅ Name updated successfully! "

        if new_password:
            if new_password == confirm_password:
                users[user_email]['password'] = new_password
                message += "🔐 Password updated successfully!"
            else:
                message = "❌ Passwords do not match!"

        return render_template('edit_profile.html', user_name=session['user']['name'], message=message)

    return render_template('edit_profile.html', user_name=user_name)


# ------------------- FEEDBACK PAGE -------------------
@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if 'user' not in session:
        return redirect(url_for('login'))

    user_email = session['user']['email']
    user_name = users[user_email]['name']  # ✅ fetch updated name

    sentiment = None
    if request.method == 'POST':
        feedback_text = request.form['feedback'].lower()

        if any(word in feedback_text for word in ['good', 'great', 'awesome', 'love', 'helpful']):
            sentiment = "😊 Thanks for your positive feedback!"
        elif any(word in feedback_text for word in ['bad', 'poor', 'slow', 'error']):
            sentiment = "😔 Sorry! We'll work to improve your experience."
        else:
            sentiment = "👍 Thanks for sharing your thoughts!"

    return render_template('feedback.html', sentiment=sentiment, user=user_name)


# ------------------- CHATBOT PAGE -------------------
@app.route('/chatbot', methods=['GET', 'POST'])
def chatbot():
    if 'user' not in session:
        return redirect(url_for('login'))

    user_email = session['user']['email']
    user_name = users[user_email]['name']  # ✅ fetch latest name

    reply = None
    if request.method == 'POST':
        message = request.form['message'].lower()

        if "hello" in message or "hi" in message:
            reply = f"Hey {user_name}! 👋 How can I assist you with your event today?"
        elif "predict" in message:
            reply = "To predict event details, go to the 'Event Prediction' page and fill the form!"
        elif "cost" in message:
            reply = "💰 Costs depend on guest count, venue, and event type — usually 90-110% of your budget."
        elif "feedback" in message:
            reply = "You can share your feedback anytime using the Feedback button!"
        elif "profile" in message:
            reply = "You can check your event history in the Profile section!"
        elif "bye" in message:
            reply = "Goodbye! 👋 Have a great day!"
        else:
            reply = "🤖 I'm still learning! Try asking about cost, prediction, profile, or feedback."

    return render_template('chatbot.html', reply=reply, user=user_name)


# ------------------- CONTACT US PAGE -------------------
@app.route('/contact')
def contact():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('contact.html')


# ------------------- MAIN -------------------
if __name__ == "__main__":
    app.run(debug=True)
