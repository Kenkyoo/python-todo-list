# 📝 Todo App

A simple and elegant task manager built with PySide6 (Qt for Python) featuring a modern dark theme and persistent storage.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![PySide6](https://img.shields.io/badge/PySide6-6.0+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## ✨ Features

- ✅ Add, delete, and check off tasks
- 💾 Automatic data persistence using pickle
- 🎨 Modern dark theme UI
- ⌨️ Keyboard shortcuts (Enter to add tasks)
- 🖱️ Intuitive interface with hover effects
- 💜 Catppuccin-inspired color scheme

## 📸 Screenshot

![Todo App Screenshot](img.png)
*Add your screenshot here*

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/todo-app.git
cd todo-app
```

2. Install dependencies:
```bash
pip install PySide6
```

## 💻 Usage

Run the application:
```bash
python main.py
```

### Controls

- **Add Task**: Type in the text field and press Enter or click the "➕ Add" button
- **Complete Task**: Click the checkbox next to a task
- **Delete Task**: Select a task and click the "🗑️ Delete" button

## 📦 Data Storage

Tasks are automatically saved to `datos.pkl` in the same directory as the application. The file stores:
- Task text
- Completion status (checked/unchecked)

Your tasks will persist between application sessions.

## 🎨 Customization

The app uses Qt Style Sheets (QSS) for styling. You can customize the appearance by modifying the `setStyleSheet()` section in the code.

### Color Scheme

The current theme uses these main colors:
- Background: `#181825`
- Secondary: `#1e1e2e`
- Accent: `#cba6f7` (purple)
- Text: `#cdd6f4`
- Hover: `#b4befe`

## 🛠️ Built With

- [PySide6](https://doc.qt.io/qtforpython/) - Qt for Python
- [Python](https://www.python.org/) - Programming language
- [Pickle](https://docs.python.org/3/library/pickle.html) - Data serialization

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🙏 Acknowledgments

- Inspired by the [Catppuccin](https://github.com/catppuccin/catppuccin) color scheme
- Qt/PySide6 documentation and community