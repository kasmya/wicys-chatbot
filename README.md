# WiCyS Chatbot 🤖

An interactive chatbot web application built with Python (Flask) and modern HTML/CSS, designed to provide engaging conversations with a clean, user-friendly interface.

## 🌟 Features

- **Interactive Chat Interface**: Clean, modern chat UI with message bubbles
- **Backend Processing**: Python Flask server handling chat logic and responses
- **Responsive Design**: Works well on both desktop and mobile devices
- **Simple Deployment**: Easy to set up and run locally
- **Visual Appeal**: Attractive color scheme with purple accents and smooth animations

## 📁 Project Structure

```
wicys-chatbot/
├── chatbot/
│   ├── app.py              # Main Flask application
│   ├── templates/
│   │   └── index.html      # Main chat interface
│   └── static/
│       ├── style.css       # Styling for the application
│       └── script.js       # Frontend JavaScript logic
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/kasmya/wicys-chatbot.git
   cd wicys-chatbot
   ```

2. **Set up a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   cd chatbot
   python app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:5000` to start chatting!

## 🛠️ Technologies Used

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with responsive design principles
- **Communication**: AJAX for seamless message exchange

## 📊 Technical Details

The project consists of:
- **HTML (68.4%)**: Structure and layout of the chat interface
- **Python (31.6%)**: Server-side logic and routing

## 🤝 Contributing

Contributions are welcome! If you'd like to improve this chatbot:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available for modification and distribution.

## 👩‍💻 About WiCyS

WiCyS (Women in Cybersecurity) is a community dedicated to the recruitment, retention, and advancement of women in cybersecurity. This chatbot project demonstrates technical skills in web development and backend programming.

## 🐛 Troubleshooting

If you encounter issues:

1. Ensure all dependencies are installed: `pip install -r requirements.txt`
2. Check that port 5000 is available on your machine
3. Verify you're running the app from the correct directory
