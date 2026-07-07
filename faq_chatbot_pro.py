import pandas as pd

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime

def send_message():

    question = user_entry.get().strip()

    if question == "":
        return

    current_time = datetime.now().strftime("%I:%M %p")
    user_embedding = model.encode(
        [question],
        convert_to_numpy=True
    )

    similarity = cosine_similarity(
        user_embedding,
        faq_embeddings
    )
    
    best_match = similarity.argmax()

    confidence = similarity[0][best_match]

    if confidence < 0.45:
        answer = (
            "Sorry, I couldn't find a relevant answer. "
            "Please try asking your question differently."
        )
    else:
        answer = faq.iloc[best_match]["Answer"]

    chat_area.config(state=tk.NORMAL)

    chat_area.insert(tk.END, f"\n[{current_time}]\n", "time")

    chat_area.insert(tk.END, f"👤 You:\n{question}\n\n", "user")

    chat_area.insert(tk.END, f"🤖 Bot:\n{answer}\n\n", "bot")
    chat_area.tag_config("user", foreground="#4FC3F7")
    chat_area.tag_config("bot", foreground="#90EE90")
    chat_area.tag_config("time", foreground="#AAAAAA", justify="center")
    chat_area.config(state=tk.DISABLED)
    chat_area.tag_config("user", foreground="#4FC3F7")
    chat_area.tag_config("bot", foreground="#90EE90")
    chat_area.tag_config("time", foreground="#AAAAAA")
    chat_area.see(tk.END)

    user_entry.delete(0, tk.END)


def clear_chat():

    chat_area.config(state=tk.NORMAL)

    chat_area.delete("1.0", tk.END)

    chat_area.insert(
    tk.END,
    "══════════════════════════════════════════════════════\n\n"
    "            🤖 FAQ Chatbot Pro\n\n"
    "      AI-Powered Customer Support Assistant\n\n"
    "══════════════════════════════════════════════════════\n\n"
    "👋 Welcome!\n\n"
    "I can help you with:\n\n"
    "🔑 Password & Login\n"
    "👤 Account Settings\n"
    "📦 Orders\n"
    "🚚 Delivery\n"
    "💳 Payments\n"
    "💸 Refunds\n"
    "📞 Customer Support\n\n"
    "💬 Type your question below and press Enter or click Send.\n\n"
    "══════════════════════════════════════════════════════\n\n"
)

    chat_area.config(state=tk.DISABLED)
    # ---------------- AI ---------------- #

faq = pd.read_csv("faq.csv")

model = SentenceTransformer("all-MiniLM-L6-v2")

faq_embeddings = model.encode(
    faq["Question"].tolist(),
    convert_to_numpy=True
)
# ---------------- WINDOW ---------------- #

root = tk.Tk()
root.title("FAQ Chatbot Pro")
root.geometry("900x650")
root.configure(bg="#1E1E1E")

# ---------------- TITLE ---------------- #

title = tk.Label(
    root,
    text="🤖 FAQ Chatbot Pro",
    font=("Segoe UI", 22, "bold"),
    bg="#1E1E1E",
    fg="#00D4FF"
)

title.pack(pady=15)

# ---------------- CHAT AREA ---------------- #

chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Segoe UI", 11),
    bg="#2B2B2B",
    fg="white",
    insertbackground="white",
    relief="flat",
    padx=15,
    pady=15
)

chat_area.pack(
    padx=20,
    pady=10,
    fill="both",
    expand=True
)

chat_area.insert(
    tk.END,
    "🤖 Welcome to FAQ Chatbot Pro!\n\n"
)

chat_area.insert(
    tk.END,
    "I can answer questions about:\n\n"
)

chat_area.insert(
    tk.END,
    "• Passwords\n"
    "• Orders\n"
    "• Refunds\n"
    "• Payments\n"
    "• Delivery\n"
    "• Customer Support\n\n"
)

chat_area.insert(
    tk.END,
    "Type your question below.\n\n"
)
chat_area.insert(
    tk.END,
    "🤖 Welcome to FAQ Chatbot Pro!\n\n"
    "Ask me anything.\n\n"
)

chat_area.config(state=tk.DISABLED)

# ---------------- INPUT FRAME ---------------- #

input_frame = tk.Frame(
    root,
    bg="#1E1E1E"
)

input_frame.pack(
    fill="x",
    padx=20,
    pady=15
)

user_entry = tk.Entry(
    input_frame,
    font=("Segoe UI", 12),
    bg="#3A3A3A",
    fg="white",
    insertbackground="white",
    relief="flat"
)

user_entry.pack(
    side=tk.LEFT,
    fill="x",
    expand=True,
    padx=(0,10),
    ipady=8
)

send_btn = tk.Button(
    input_frame,
    text="Send",
    bg="#0078D7",
    fg="white",
    font=("Segoe UI",11,"bold"),
    width=10,
    command=send_message
)
send_btn.pack(side=tk.LEFT,padx=5)

clear_btn = tk.Button(
    input_frame,
    text="Clear",
    bg="#555555",
    fg="white",
    font=("Segoe UI",11,"bold"),
    width=10,
    command=clear_chat
)

clear_btn.pack(side=tk.LEFT,padx=5)

exit_btn = tk.Button(
    input_frame,
    text="Exit",
    bg="#C0392B",
    fg="white",
    font=("Segoe UI",11,"bold"),
    width=10,
    command=root.destroy
)

exit_btn.pack(side=tk.LEFT,padx=5)

# ---------------- STATUS BAR ---------------- #

status = tk.Label(
    root,
    text="🟢 AI Ready",
    bg="#121212",
    fg="white",
    anchor="w"
)

status.pack(
    fill="x",
    side="bottom"
)

root.mainloop()