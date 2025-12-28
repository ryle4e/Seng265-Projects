from blogging.exception.invalid_login_exception import InvalidLoginException
from PyQt6.QtWidgets import QMainWindow, QGridLayout, QVBoxLayout, QLabel, QWidget, QLineEdit
from PyQt6.QtWidgets import QPushButton, QMessageBox
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt

class LoginGUI(QMainWindow):
    def __init__(self, parent):
        super().__init__()
        self.parent = parent
        self.controller = parent.controller
        self.setStyleSheet("""
                            color: #d95291;
                            background-color: #fadae6;
                           """)
        
        self.setWindowTitle("Login (づ￣ ³￣)づ")

        main_layout = QVBoxLayout()

        icon = QLabel()
        pixmap = QPixmap("blogging/gui/assets/cat.png")
        icon.setPixmap(pixmap)
        icon.setScaledContents(True)
        icon.setMaximumSize(100,100)
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)

        main_layout.addWidget(icon)

        layout = QGridLayout()
        label_username = QLabel("Username")
        self.textbox_username = QLineEdit()
        label_password = QLabel("Password")
        self.textbox_password = QLineEdit()
        self.textbox_password.setEchoMode(QLineEdit.EchoMode.Password)
        self.login_button = QPushButton("Login")
        self.quit_button = QPushButton("Quit")

        layout.addWidget(label_username, 0, 0)
        layout.addWidget(self.textbox_username, 0, 1)
        layout.addWidget(label_password, 1, 0)
        layout.addWidget(self.textbox_password, 1, 1)
        layout.addWidget(self.login_button, 2, 0)
        layout.addWidget(self.quit_button, 2, 1)

        main_layout.addLayout(layout)

        self.textbox_password.returnPressed.connect(self.login_handler)
        self.login_button.clicked.connect(self.login_handler)
        self.quit_button.clicked.connect(self.close_login_window)

        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

    def login_handler(self):
        logged_in = False
        try:
            username = self.textbox_username.text()
            password = self.textbox_password.text()
            self.parent.controller.login(username, password)
            logged_in = True
            # reset log_in after logging out
            self.textbox_password.setText("")
            self.textbox_username.setText("")
        except InvalidLoginException:
            QMessageBox.warning(self, "That's not right.", "Booooo...Wrong username or password. (╥﹏╥)")
        if logged_in:
            self.close_login_window()
            self.parent.set_blog_widget() # list all blogs on login
            self.parent.show()

    def close_login_window(self):
        self.close()

