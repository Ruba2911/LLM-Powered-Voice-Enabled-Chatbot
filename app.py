from flask import Flask, render_template, request, jsonify, redirect
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, login_required, logout_user, UserMixin, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = "secret123"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"

db = SQLAlchemy(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ======================
# DATABASE MODELS
# ======================

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50))
    password = db.Column(db.String(200))


class Chat(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    title = db.Column(db.String(200))
    pinned = db.Column(db.Boolean, default=False)


class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    chat_id = db.Column(db.Integer)
    role = db.Column(db.String(20))
    content = db.Column(db.Text)


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# ======================
# 🔊 VOICE FUNCTION (gTTS)
# ======================

def generate_voice(text):
    try:
        from gtts import gTTS

        if not os.path.exists("static"):
            os.makedirs("static")

        file_path = os.path.join("static", "voice.mp3")

        tts = gTTS(text=text, lang="en")
        tts.save(file_path)

        print("✅ Voice generated (gTTS)")

        return "/static/voice.mp3"

    except Exception as e:
        print("Voice Error:", e)
        return None


# ======================
# LOGIN
# ======================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        user = User.query.filter_by(username=request.form["username"]).first()

        if user and check_password_hash(user.password, request.form["password"]):
            login_user(user)
            return redirect("/")

    return render_template("login.html")


# ======================
# REGISTER
# ======================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        password = generate_password_hash(request.form["password"])

        new_user = User(
            username=request.form["username"],
            password=password
        )

        db.session.add(new_user)
        db.session.commit()

        return redirect("/login")

    return render_template("register.html")


# ======================
# HOME
# ======================

@app.route("/")
@login_required
def home():
    chats = Chat.query.filter_by(user_id=current_user.id).order_by(Chat.pinned.desc()).all()
    return render_template("index.html", chats=chats, active_chat=None)
# ======================
# LOAD CHAT
# ======================

@app.route("/chat/<int:chat_id>")
@login_required
def load_chat(chat_id):

    chats = Chat.query.filter_by(user_id=current_user.id).order_by(Chat.pinned.desc()).all()
    messages = Message.query.filter_by(chat_id=chat_id).all()

    return render_template(
        "index.html",
        chats=chats,
        messages=messages,
        active_chat=chat_id
    )


# ======================
# NEW CHAT
# ======================

@app.route("/new_chat")
@login_required
def new_chat():

    chat = Chat(user_id=current_user.id, title="New Chat")
    db.session.add(chat)
    db.session.commit()

    return redirect(f"/chat/{chat.id}")


# ======================
# ASK AI
# ======================

@app.route("/ask", methods=["POST"])
@login_required
def ask():

    message = request.json["message"]
    chat_id = request.json["chat_id"]

    # Save user message
    db.session.add(Message(
        chat_id=chat_id,
        role="user",
        content=message
    ))
    db.session.commit()

    # Get chat history
    history = Message.query.filter_by(chat_id=chat_id).all()

    # System prompt for structured output
    messages = [
        {
            "role": "system",
            "content": """
You are a helpful assistant.

Always format responses in a clean structured way:
- Use headings
- Use bullet points
- Use numbered lists
- Highlight important terms using **bold**
- Keep answers easy to read and well spaced
- Avoid long paragraphs
"""
        }
    ]

    # Add history messages
    for msg in history:
        messages.append({
            "role": msg.role,
            "content": msg.content
        })

    # Call AI (ONLY ONCE)
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )

    ai_reply = response.choices[0].message.content

    # Save AI response
    db.session.add(Message(
        chat_id=chat_id,
        role="assistant",
        content=ai_reply
    ))
    db.session.commit()

    # 🔊 Generate voice
    audio_url = generate_voice(ai_reply)

    # Return response
    return jsonify({
        "reply": ai_reply,
        "audio": audio_url if audio_url else ""
    })

# ======================
# RENAME / DELETE / PIN
# ======================

@app.route("/rename_chat", methods=["POST"])
@login_required
def rename_chat():
    data = request.json
    chat = Chat.query.get(data["id"])
    chat.title = data["name"]
    db.session.commit()
    return {"status":"ok"}


@app.route("/delete_chat", methods=["POST"])
@login_required
def delete_chat():
    data = request.json
    Message.query.filter_by(chat_id=data["id"]).delete()
    Chat.query.filter_by(id=data["id"]).delete()
    db.session.commit()
    return {"status":"ok"}


@app.route("/pin_chat", methods=["POST"])
@login_required
def pin_chat():
    data = request.json
    chat = Chat.query.get(data["id"])
    chat.pinned = True
    db.session.commit()
    return {"status":"ok"}


# ======================
# IMAGE UPLOAD
# ======================

@app.route("/upload_image", methods=["POST"])
@login_required
def upload_image():

    file = request.files["image"]
    chat_id = request.form.get("chat_id")

    if not os.path.exists("static/uploads"):
        os.makedirs("static/uploads")

    import time
    filename = str(int(time.time())) + "_" + file.filename
    path = os.path.join("static/uploads", filename)

    file.save(path)

    image_url = "/" + path

    db.session.add(Message(
        chat_id=chat_id,
        role="user",
        content=image_url
    ))
    db.session.commit()

    return jsonify({"url": image_url})


# ======================
# LOGOUT
# ======================

@app.route("/logout")
def logout():
    logout_user()
    return redirect("/login")



# ======================

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)