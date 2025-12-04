import pickle

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QHBoxLayout,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

try:
    with open("datos.pkl", "rb") as f:
        db = pickle.load(f)
except (FileNotFoundError, EOFError):
    db = []


def save():
    with open("datos.pkl", "wb") as f:
        pickle.dump(db, f)


def add():
    x = input.text()
    if not x:
        return
    db.append({"text": x, "done": False})
    item = QListWidgetItem()
    list.addItem(item)
    chk = QCheckBox(x)
    list.setItemWidget(item, chk)
    chk.stateChanged.connect(lambda s, i=item: update(i))
    input.clear()
    save()


def update(item):
    row = list.row(item)
    widget = list.itemWidget(item)
    db[row]["done"] = widget.isChecked()
    save()


def delete():
    row = list.currentRow()
    if row >= 0:
        db.pop(row)
        list.takeItem(row)
        save()


app = QApplication([])

app.setStyle("Fusion")

window = QWidget()
window.setWindowTitle("My Tasks")
window.setMinimumSize(400, 500)

layout = QVBoxLayout(window)
layout.setContentsMargins(20, 20, 20, 20)
layout.setSpacing(15)

list = QListWidget()
list.setAlternatingRowColors(True)

input = QLineEdit()
input.setPlaceholderText("Add a new task...")
input.returnPressed.connect(add)

button_layout = QHBoxLayout()
btn_add = QPushButton("➕ Add")
btn_del = QPushButton("🗑️ Delete")

btn_add.clicked.connect(add)
btn_del.clicked.connect(delete)

button_layout.addWidget(btn_add)
button_layout.addWidget(btn_del)

layout.addWidget(list)
layout.addWidget(input)
layout.addLayout(button_layout)

window.setStyleSheet("""
    QWidget {
        background-color: #181825;
        font-family: 'Victor Mono', Arial, sans-serif;
    }

    QLineEdit {
        padding: 12px;
        border: 1px solid #ddd;
        border-radius: 8px;
        font-size: 14px;
        background-color: #1e1e2e;
    }

    QLineEdit:focus {
        border: 1px solid #f2cdcd;
        border-radius: 8px;
    }

        QListWidget {
            border: 1px solid #f2cdcd;
            border-radius: 8px;
            background-color: #1e1e2e;
            padding: 5px;
            font-size: 18px;
        }

        QListWidget::item {
            background-color: #1e1e2e;
            margin-top: 15px;
            padding: 2px;
        }

        QListWidget::item:selected {
            background-color: #cba6f7;
            color: #cdd6f4;
        }

        QListWidget::item:hover {
            background-color: #b4befe;
        }
    QCheckBox {
        color: #cdd6f4;
        font-size: 18px;
        background-color: #1e1e2e;
        padding: 4px 20px;
    }
    QPushButton {
        padding: 12px 24px;
        border: none;
        border-radius: 8px;
        font-size: 14px;
        font-weight: bold;
        color: white;
    }

    QPushButton#addBtn {
        background-color: #cba6f7;
    }

    QPushButton#addBtn:hover {
        background-color: #89b4fa;
    }

    QPushButton#delBtn {
        background-color: #f38ba8;
    }

    QPushButton#delBtn:hover {
        background-color: #eba0ac;
    }

    QPushButton:pressed {
        padding: 13px 23px 11px 25px;
    }
""")

btn_add.setObjectName("addBtn")
btn_del.setObjectName("delBtn")

for task in db:
    item = QListWidgetItem()
    list.addItem(item)
    chk = QCheckBox(task["text"])
    chk.setChecked(task["done"])
    list.setItemWidget(item, chk)
    chk.stateChanged.connect(lambda s, i=item: update(i))

window.show()
app.exec()
save()
