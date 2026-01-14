from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QTextEdit, QLineEdit, QPushButton
)

from brain.ai_engine import process_query
from voice.voice_module import speak, listen


class JarvisGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ultimate Jarvis AI Assistant")
        self.setGeometry(100, 100, 800, 600)

        self.layout = QVBoxLayout()

        # Chat area
        self.chat_area = QTextEdit()
        self.chat_area.setReadOnly(True)
        self.layout.addWidget(self.chat_area)

        # Input box
        self.input_text = QLineEdit()
        self.input_text.setPlaceholderText("Type your command...")
        self.layout.addWidget(self.input_text)

        # Send button
        self.send_button = QPushButton("Send")
        self.layout.addWidget(self.send_button)

        # 🎤 MIC BUTTON (IMPORTANT)
        self.mic_button = QPushButton("🎤 Speak")
        self.layout.addWidget(self.mic_button)

        self.setLayout(self.layout)

        # Signals
        self.send_button.clicked.connect(self.send_command)
        self.input_text.returnPressed.connect(self.send_command)
        self.mic_button.clicked.connect(self.mic_command)

    # ⌨️ TEXT COMMAND
    def send_command(self):
        command = self.input_text.text().strip()
        if not command:
            return

        self.chat_area.append(f"You: {command}")
        self.input_text.clear()

        response = self.safe_ai_call(command)

        self.chat_area.append(f"Jarvis: {response}")
        speak(response)

    # 🎤 MIC COMMAND
    def mic_command(self):
        self.chat_area.append("🎤 Listening...")

        while True:
            command = listen()

            if not command:
                continue

            self.chat_area.append(f"You: {command}")
 
            if "stop listening" in command or "exit" in command:
                self.chat_area.append("Jarvis: Okay, stopping listening")
                speak("Okay, stopping listening")
                break

            response = self.safe_ai_call(command)

            self.chat_area.append(f"Jarvis: {response}")
            speak(response)

    # 🛡️ SAFE AI CALL
    def safe_ai_call(self, command):
        try:
            return process_query(command)
        except Exception as e:
            print("AI ERROR:", e)
            return "System error occurred"


if __name__ == "__main__":
    import sys
    app = QApplication(sys.argv)
    window = JarvisGUI()
    window.show()
    sys.exit(app.exec_())
