import tkinter as tk


def send_message():
    user_message = entry.get().lower().strip()

    chat_box.config(state=tk.NORMAL)
    chat_box.insert(tk.END, "You: " + user_message + "\n")

    if user_message == "hello":
        bot_reply = "Hi!"
    elif user_message == "how are you":
        bot_reply = "I'm fine, thanks!"
    elif user_message == "what is your name":
        bot_reply = "My name is ChatBot."
    elif user_message == "who made you":
        bot_reply = "I was created using Python."
    elif user_message == "bye":
        bot_reply = "Goodbye! Have a nice day."
    else:
        bot_reply = "Sorry, I don't understand that."

    chat_box.insert(tk.END, "Bot: " + bot_reply + "\n\n")
    chat_box.config(state=tk.DISABLED)

    entry.delete(0, tk.END)

    if user_message == "bye":
        root.after(1500, root.destroy)


root = tk.Tk()
root.title("Basic ChatBot")
root.geometry("500x500")
root.resizable(False, False)


title = tk.Label(root, text="🤖 Basic ChatBot",
                 font=("Arial", 18, "bold"))
title.pack(pady=10)

chat_box = tk.Text(root, height=20, width=58, state=tk.DISABLED)
chat_box.pack(pady=5)


frame = tk.Frame(root)
frame.pack(pady=10)

entry = tk.Entry(frame, width=40, font=("Arial", 12))
entry.grid(row=0, column=0, padx=5)

send_btn = tk.Button(frame, text="Send", command=send_message,
                     bg="blue", fg="white")
send_btn.grid(row=0, column=1)


entry.bind("<Return>", lambda event: send_message())

root.mainloop()