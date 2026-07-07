# 🤖 FAQ Chatbot Pro

An AI-powered desktop chatbot built with **Python**, **Tkinter**, and **Sentence Transformers**. The chatbot answers frequently asked questions by understanding the meaning of user queries through semantic search, providing accurate and relevant responses in a modern graphical interface.

---

## 📌 Features

- 💬 Modern dark-themed GUI using Tkinter
- 🤖 AI-powered semantic search using Sentence Transformers
- 📚 FAQ matching with cosine similarity
- 🕒 Timestamped chat messages
- ⌨️ Press Enter to send messages
- 🧹 Clear Chat functionality
- 📜 Scrollable chat window
- 📂 Easy-to-update FAQ dataset (CSV)
- 🚪 Exit button for closing the application

---

## 🛠️ Technologies Used

- Python 3
- Tkinter
- Pandas
- Sentence Transformers
- Scikit-learn
- PyTorch

---

## 📁 Project Structure

```
FAQ_Chatbot/
│
├── faq_chatbot_pro.py      # Main application
├── faq.csv                 # FAQ dataset
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
├── screenshot.png          # Application screenshot
├── .gitignore              # Git ignore file
└── venv/                   # Virtual environment (not uploaded)
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/savithachandru24/FAQ_Chatbot.git
```

### 2. Navigate to the project folder

```bash
cd FAQ_Chatbot
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python faq_chatbot_pro.py
```

---

## 💡 How It Works

1. The chatbot loads questions and answers from `faq.csv`.
2. Each FAQ question is converted into a semantic embedding using **Sentence Transformers**.
3. When a user asks a question, it is converted into an embedding.
4. Cosine similarity is used to compare the user's question with all stored FAQs.
5. The chatbot returns the most relevant answer.

---

## 📸 Application Screenshot

> Replace this section with your application screenshot.

![FAQ Chatbot](screenshot.png)

---

## 🔮 Future Enhancements

- 🎤 Voice input using Speech Recognition
- 🔊 Text-to-Speech for chatbot responses
- 🌐 Multi-language support
- 🗄️ Database integration
- ☁️ Cloud deployment
- 🧠 Support for larger FAQ knowledge bases

---

## 👩‍💻 Author

**Savitha Chandru**

Developed as part of the **CodeAlpha AI Internship**.

---

## 📄 License

This project is created for educational and learning purposes.