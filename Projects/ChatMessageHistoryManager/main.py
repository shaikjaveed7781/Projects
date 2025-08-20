import time
from collections import deque


class Message:
    def __init__(self, text):
        self.text = text
        self.timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

    def __str__(self):
        return f"[{self.timestamp}] {self.text}"


class ChatManager:
    def __init__(self):
        self.message_queue = deque()   # Queue for incoming messages
        self.undo_stack = []           # Stack for undo actions
        self.redo_stack = []           # Stack for redo actions

    def send_message(self, text):
        msg = Message(text)
        self.message_queue.append(msg)
        self.undo_stack.append(msg)
        self.redo_stack.clear()  # Once new message is sent, redo history resets
        print(f"Sent: {msg}")

    def view_history(self):
        if not self.message_queue:
            print("No messages yet.")
            return
        print("\nChat History:")
        for msg in self.message_queue:
            print(msg)

    def undo_message(self):
        if not self.undo_stack:
            print("Nothing to undo.")
            return
        msg = self.undo_stack.pop()
        self.redo_stack.append(msg)
        self.message_queue.remove(msg)
        print(f"Undone: {msg}")

    def redo_message(self):
        if not self.redo_stack:
            print("Nothing to redo.")
            return
        msg = self.redo_stack.pop()
        self.message_queue.append(msg)
        self.undo_stack.append(msg)
        print(f"Redone: {msg}")


# Example Run
if __name__ == "__main__":
    chat = ChatManager()

    chat.send_message("Hello!")
    chat.send_message("How are you?")
    chat.view_history()

    chat.undo_message()
    chat.view_history()

    chat.redo_message()
    chat.view_history()
