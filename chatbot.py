
def chat_response(msg):
    msg = msg.lower()
    if 'hello' in msg or 'hi' in msg:
        return 'Hello! How can I assist you with your event?'
    elif 'venue' in msg:
        return 'You can choose venues based on your city and budget. We suggest checking local halls or open grounds.'
    elif 'budget' in msg:
        return 'You can enter your budget on the predict page to get an estimated event cost.'
    elif 'thanks' in msg:
        return 'You are welcome! 😊'
    else:
        return 'I can help with event cost, venue or schedule related questions.'
