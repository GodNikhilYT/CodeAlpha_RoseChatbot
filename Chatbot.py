# ==========================================================
# Project      : Rose AI Chatbot
# Description  : A rule-based AI chatbot with a modern GUI
#                developed using Python and CustomTkinter.
#
# Features:
# - Modern ChatGPT-style interface
# - Dark mode UI
# - Rule-based conversation
# - Date & Time support
# - Random jokes
# - User-friendly chat experience
#
# Developed By : Nikhil Choudhary
# Language     : Python 3
# GUI Library  : CustomTkinter
# Version      : 1.0
# Year         : 2026
# ==========================================================
import customtkinter as ctk
from PIL import Image
import random

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("🌹 Rose AI Chatbot")
app.geometry("700x750")

# ---------------- Header ----------------

header = ctk.CTkFrame(app, height=80)
header.pack(fill="x")

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(BASE_DIR, "image", "rose.jpg")

logo = ctk.CTkImage(
    light_image=Image.open(IMAGE_PATH),
    dark_image=Image.open(IMAGE_PATH),
    size=(60,60)
)

img = ctk.CTkLabel(header, image=logo, text="")
img.pack(side="left", padx=15, pady=10)

title = ctk.CTkLabel(
    header,
    text="Rose AI Chatbot",
    font=("Arial",22,"bold")
)
title.pack(side="left")

# ---------------- Chat Area ----------------

chat_frame = ctk.CTkScrollableFrame(app)
chat_frame.pack(fill="both", expand=True, padx=10, pady=10)

def add_message(sender, message):

    color = "#2B5278" if sender=="You" else "#3A3A3A"

    bubble = ctk.CTkFrame(
        chat_frame,
        fg_color=color,
        corner_radius=15
    )

    bubble.pack(
        anchor="e" if sender=="You" else "w",
        pady=6,
        padx=8
    )

    label = ctk.CTkLabel(
        bubble,
        text=f"{sender}: {message}",
        wraplength=420,
        justify="left",
        font=("Arial",15)
    )

    label.pack(padx=12,pady=10)

# Welcome message

add_message("Rose","Hello 👋 I'm Rose. How can I help you today?")

# ---------------- Bot Logic ----------------

def reply(text):

    msg = text.lower()

    if msg in ["hi","hello","hey"]:
        return "Hello! 😊"

    elif "name" in msg:
        return "My name is Rose 🌹"

    elif "how are you" in msg:
        return "I'm doing great! Thanks for asking."

    elif "creator" in msg or "created" in msg:
        return (
            "🌹 I was developed by Nikhil Choudhary.\n"
            "💻 Built with Python and CustomTkinter.\n"
            "😊 Thank you for asking!"
        )

    elif "time" in msg:
        from datetime import datetime
        return datetime.now().strftime("Current time is %I:%M %p")

    elif "date" in msg:
        from datetime import datetime
        return datetime.now().strftime("%d-%m-%Y")

    elif "joke" in msg:

        jokes = [
            "Why do programmers love Python? Because it's hiss-terical! 🐍",
            "Debugging: Removing the needles from the haystack.",
            "Why did the computer sneeze? It had a virus!"
        ]

        return random.choice(jokes)

    elif msg in ["bye","exit","quit"]:
        return "Goodbye 👋 Have a wonderful day."

    else:
        return "Sorry, I don't understand that."

# ---------------- Input ----------------

bottom = ctk.CTkFrame(app)
bottom.pack(fill="x", padx=10, pady=10)

entry = ctk.CTkEntry(
    bottom,
    placeholder_text="Type your message...",
    height=40
)

entry.pack(side="left", fill="x", expand=True, padx=5)

def send():

    text = entry.get().strip()

    if text == "":
        return

    add_message("You", text)

    bot = reply(text)

    add_message("Rose", bot)

    entry.delete(0,"end")

send_btn = ctk.CTkButton(
    bottom,
    text="Send",
    width=100,
    command=send
)

send_btn.pack(side="right", padx=5)

entry.bind("<Return>", lambda e: send())

app.mainloop()
# -----------------------------------------
# Rose AI Chatbot
# Developed by: Nikhil Choudhary
# Language: Python
# GUI: CustomTkinter
# Version: 1.0
# -----------------------------------------