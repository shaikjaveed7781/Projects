# Chat Message History Manager

## 📌 Project Overview
This is a **Chat Message History Manager** implemented in Python.  
It simulates a chat system where you can:
- Send messages
- View chat history
- Undo sent messages
- Redo undone messages  

## ⚙️ Tech Requirements
- **Queue** (`collections.deque`) → Stores incoming messages in order.
- **Stack** (`list`) → Used for undo and redo actions.
- **Timestamps** → Each message is stored with the time it was sent.

## 🛠 Features
1. **Send Message** → Adds a new message with a timestamp.  
2. **View History** → Displays all messages in chronological order.  
3. **Undo Message** → Removes the last sent message (LIFO using stack).  
4. **Redo Message** → Restores the last undone message.  

## ▶️ Example Run
```text
✅ Sent: [2025-08-20 22:10:01] Hello!
✅ Sent: [2025-08-20 22:10:05] How are you?

📜 Chat History:
[2025-08-20 22:10:01] Hello!
[2025-08-20 22:10:05] How are you?

↩️ Undone: [2025-08-20 22:10:05] How are you?

📜 Chat History:
[2025-08-20 22:10:01] Hello!

🔁 Redone: [2025-08-20 22:10:05] How are you?

📜 Chat History:
[2025-08-20 22:10:01] Hello!
[2025-08-20 22:10:05] How are you!
