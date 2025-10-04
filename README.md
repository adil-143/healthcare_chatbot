# 🏥 Healthcare Chatbot

An AI-based healthcare chatbot built using **Python (Flask)** that answers basic health-related queries.
It includes a **web interface (HTML + CSS + JS)** for chatting with the bot.

---

## 📌 Features

* Simple and interactive **chat UI** (like a messaging app).
* Backend built with **Flask**.
* AI/logic layer can be extended (currently rule-based).
* Organized project structure with `templates/` and `static/` folders.
* Easy to deploy and run locally.

---

## 📂 Project Structure

```
healthcare-chatbot/
│── app.py               # Flask backend (routes + chatbot logic)
│── requirements.txt     # List of dependencies
│── .gitignore           # Files/folders ignored by Git
│── templates/
│     └── index.html     # Chatbot UI page
│── static/
│     ├── css/           # (Optional) Stylesheets for chatbot UI
│     ├── js/            # (Optional) JavaScript files
│     └── images/        # (Optional) Any images/icons used
```

👉 **Note on `static/` folder:**

* Put your **CSS files** inside `static/css/` (e.g., `style.css`).
* Put your **JavaScript files** inside `static/js/`.
* Put any **images/icons** inside `static/images/`.
* These files load automatically in HTML using `url_for('static', filename='...')`.

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/healthcare-chatbot.git
cd healthcare-chatbot
```

### 2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # On Windows
source venv/bin/activate  # On Linux/Mac
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Flask App

```bash
python app.py
```

### 5. Open in Browser

Go to 👉 `http://127.0.0.1:5000/`

---

## 💡 Example Queries

Try asking:

* "I have a fever"
* "Suggest a healthy diet"
* "What are the symptoms of diabetes?"

---

## 🚀 Future Improvements

* Add **Machine Learning/NLP** for smarter responses.
* Connect to a **database** (store chat history, user info).
* Deploy to **Heroku, Render, or AWS** for public access.

---

## 🤝 Contributing

1. Fork the repo
2. Create a new branch (`feature-xyz`)
3. Commit changes
4. Open a pull request

---

