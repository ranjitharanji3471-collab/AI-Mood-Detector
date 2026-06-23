
from tkinter import *

def detect_mood():
    text = entry.get().lower()

    if any(word in text for word in ["happy", "joyful", "cheerful", "delighted", "pleased", "glad"]):
        mood = "😊 Happy"

    elif any(word in text for word in ["sad", "upset", "depressed", "heartbroken", "miserable"]):
        mood = "😢 Sad"

    elif any(word in text for word in ["angry", "mad", "furious", "annoyed", "irritated"]):
        mood = "😡 Angry"

    elif any(word in text for word in ["excited", "thrilled", "enthusiastic", "energetic"]):
        mood = "🤩 Excited"

    elif any(word in text for word in ["tired", "sleepy", "exhausted", "fatigued"]):
        mood = "😴 Tired"

    elif any(word in text for word in ["stressed", "worried", "pressured", "overwhelmed"]):
        mood = "😓 Stressed"

    elif any(word in text for word in ["confused", "puzzled", "uncertain", "unsure"]):
        mood = "🤔 Confused"

    elif any(word in text for word in ["scared", "afraid", "frightened", "nervous"]):
        mood = "😨 Fearful"

    elif any(word in text for word in ["bored", "uninterested"]):
        mood = "🥱 Bored"

    elif any(word in text for word in ["relaxed", "calm", "peaceful"]):
        mood = "😌 Relaxed"

    elif any(word in text for word in ["motivated", "determined", "focused"]):
        mood = "💪 Motivated"

    elif any(word in text for word in ["confident", "bold"]):
        mood = "😎 Confident"

    elif any(word in text for word in ["surprised", "shocked", "amazed"]):
        mood = "😲 Surprised"

    elif any(word in text for word in ["lonely", "isolated"]):
        mood = "🥺 Lonely"

    elif any(word in text for word in ["grateful", "thankful"]):
        mood = "🙏 Grateful"

    elif any(word in text for word in ["curious", "interested"]):
        mood = "🧐 Curious"

    elif any(word in text for word in ["love", "loving", "caring"]):
        mood = "❤️ Loving"

    else:
        mood = "😐 Neutral"

    result.config(text=mood)

root = Tk()
root.title("AI Mood Detector")
root.geometry("700x500")
root.configure(bg='lightblue')
title = Label(root, text="Mood Detector", font=("Arial", 24, "bold"),bg="lightblue")
title.pack(pady=20)

entry = Entry(root, width=40, font=("Arial", 12))
entry.pack(pady=10)

button = Button(root, text="Detect Mood", command=detect_mood)
button.pack(pady=10)

result = Label(root, text="Enter your mood and click detectmood", font=("Arial", 16,"bold"),bg="lightblue")
result.pack(pady=20)

footer = Label(
    root,
    text="Developed by Ranjita Angadi",
    font=("Arial", 10),
    bg="lightblue"
)
footer.pack(side="bottom", pady=10)

def clear_text():
    entry.delete(0, END)
    result.config(text="")

clear_btn = Button(root, text="Clear", command=clear_text)
clear_btn.pack(pady=5)
exit_btn=Button(root,text="exit",
command=root.destroy)
exit_btn.pack(pady=5)
root.mainloop()
