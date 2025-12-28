import sys
from blogging.configuration import Configuration
from blogging.controller import Controller
from blogging.gui.login_gui import LoginGUI
from blogging.gui.blog_gui import BlogGUI
from blogging.gui.post_gui import PostGUI
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QAction, QIcon, QPixmap
from PyQt6.QtWidgets import QApplication, QMainWindow, QStackedLayout, QLabel, QLineEdit, QVBoxLayout, QWidget, QPushButton, QMessageBox



class BloggingGUI(QMainWindow):

    def __init__(self):
        super().__init__()
        # set autosave to True to ensure persistence is working
        self.controller = Controller()
        self.configuration = Configuration()
        self.configuration.__class__.autosave = True
        # Continue here with your code!

        # main window setup
        self.setWindowTitle("Rainbows and Sunshine ☆*:.｡.o(≧▽≦)o.｡.:*☆")
        self.setStyleSheet("""
                           color: #d95291;
                           background-color: #fadae6;
                           """)
        icon = QLabel()
        pixmap = QPixmap("blogging/gui/assets/cat.png")
        icon.setPixmap(pixmap)
        icon.setScaledContents(True)
        icon.setMaximumSize(100,100)
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # not setting window size for now
        # self.setFixedSize(QSize(1280, 800))
        self.setMinimumSize(QSize(800, 400))
        # self.setMaximumSize(QSize(2560, 1600))

        # central stack layout
        self.central_layout = QVBoxLayout()
        self.central_stacked_layout = QStackedLayout()
        self.central_layout.addWidget(icon)
        logout_button = QPushButton("Log out")
        logout_button.clicked.connect(self.log_out)
        self.central_layout.addWidget(logout_button)
        self.central_layout.addLayout(self.central_stacked_layout)

        # add blog widget
        blog_layout = QVBoxLayout()
        self.blog_gui = BlogGUI(self)
        blog_layout.addWidget(self.blog_gui)

        self.blog_widget = QWidget()
        self.blog_widget.setLayout(blog_layout)
        self.central_stacked_layout.addWidget(self.blog_widget)

        # add post widget
        post_layout = QVBoxLayout()
        back_button = QPushButton("Back to blogs")
        back_button.setIcon(QIcon("blogging/gui/assets/close.png"))
        back_button.clicked.connect(self.set_blog_widget)
        post_layout.addWidget(back_button)

        self.post_gui = PostGUI(self)
        post_layout.addWidget(self.post_gui)

        self.post_widget = QWidget()
        self.post_widget.setLayout(post_layout)
        self.central_stacked_layout.addWidget(self.post_widget)

        # central widget
        self.central_widget = QWidget()
        self.central_widget.setLayout(self.central_layout)

        # for blogs: reconstruct widget every time it's switched
        # self.set_blog_widget()

        # set central layout
        self.setCentralWidget(self.central_widget)

        # first window starts here
        self.login_gui = LoginGUI(self)
        self.login_gui.show()

    # asks the user if they're sure they want to log out
    def log_out(self):
        message = QMessageBox(self)
        message.setWindowTitle("Logging out.")
        message.setText("Are you sure...? (｡•́︿•̀｡)")
        message.setIcon(QMessageBox.Icon.Question)

        yes_button = message.addButton("Yes. Bye!", QMessageBox.ButtonRole.AcceptRole)
        no_button = message.addButton("Nevernmind.", QMessageBox.ButtonRole.RejectRole)

        message.exec()

        if message.clickedButton() is yes_button:
            self.controller.logout()
            self.hide()
            self.central_stacked_layout.setCurrentIndex(0) # set back to blog view
            self.login_gui.show()

    def set_blog_widget(self):
        self.central_stacked_layout.setCurrentIndex(0)
        self.blog_gui.handle_list() # List every blogs on login

    def set_post_widget(self):
        self.central_stacked_layout.setCurrentIndex(1)
        self.post_gui.handle_list() # List every posts on login

def main():
    app = QApplication(sys.argv)
    window = BloggingGUI()
    # window.show()
    app.exec()

if __name__ == '__main__':
    main()
