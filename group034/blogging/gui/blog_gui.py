from PyQt6.QtWidgets import QWidget, QGridLayout, QLabel, QFormLayout, QLineEdit, QPushButton, QHBoxLayout, QTableView, QMessageBox, QHeaderView
from PyQt6.QtGui import QStandardItemModel, QStandardItem
from PyQt6.QtCore import pyqtSignal, Qt
from PyQt6.QtGui import QFont, QStandardItemModel, QStandardItem, QIcon
from blogging.exception.illegal_access_exception import IllegalAccessException
from blogging.exception.illegal_operation_exception import IllegalOperationException


class BlogGUI(QWidget):
    def __init__(self, parent):
        super().__init__()
        self.parent = parent
        self.controller = parent.controller

        layout = QGridLayout()
        self.setLayout(layout)

        title = QLabel("Your Cute Blogs ☆⌒(ゝ。∂)")
        title.setStyleSheet("""
                            color: #df689d;
                            font-size: 20px;
                            font-weight: bold;
                            """)
        layout.addWidget(title, 0, 0, 1, 4)

        # fill in forms
        id = QLabel("Blog ID:")
        name = QLabel("Name:")
        url = QLabel("URL:")
        email = QLabel("Email:")

        self.text_id = QLineEdit()
        self.text_name = QLineEdit()
        self.text_url = QLineEdit()
        self.text_email = QLineEdit()

        layout.addWidget(id, 1, 0)
        layout.addWidget(self.text_id, 1, 1)
        layout.addWidget(name, 1, 2)
        layout.addWidget(self.text_name, 1, 3)
        layout.addWidget(url, 2, 0)
        layout.addWidget(self.text_url, 2, 1)
        layout.addWidget(email, 2, 2)
        layout.addWidget(self.text_email, 2, 3)

        # buttons
        self.search_button = QPushButton("Search with blog ID")
        self.create_button = QPushButton("Create blog")
        # self.update_button = QPushButton("Update")
        # self.delete_button = QPushButton("Delete")
        self.list_button = QPushButton("List all blogs")
        self.clear_button = QPushButton("Clear textboxes")

        self.search_button.setIcon(QIcon("blogging/gui/assets/search.png"))
        self.create_button.setIcon(QIcon("blogging/gui/assets/create.png"))
        # self.update_button.setIcon(QIcon("blogging/gui/assets/update.png"))
        # self.delete_button.setIcon(QIcon("blogging/gui/assets/trash.png"))
        self.list_button.setIcon(QIcon("blogging/gui/assets/arrow-bottom.png"))
        self.clear_button.setIcon(QIcon("blogging/gui/assets/close.png"))

        layout.addWidget(self.search_button, 3, 0, 1, 2)
        layout.addWidget(self.create_button, 3, 2, 1, 2)
        # layout.addWidget(self.update_button, 3, 2)
        # layout.addWidget(self.delete_button, 3, 2)
        layout.addWidget(self.list_button, 4, 0, 1, 2)
        layout.addWidget(self.clear_button, 4, 2, 1, 2)

        # table
        self.table= QTableView()
        self.model = QStandardItemModel(0, 4)
        self.model.setHorizontalHeaderLabels(["ID", "Name", "URL", "Email"])
        self.table.setModel(self.model)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        layout.addWidget(self.table, 5, 0, 1, 7)

        # define initial state
        self.text_id.setEnabled(True)
        self.text_name.setEnabled(True)
        self.text_url.setEnabled(True)
        self.text_url.setEnabled(True)

        self.search_button.setEnabled(False)
        self.create_button.setEnabled(False)
        # self.update_button.setEnabled(False)
        # self.delete_button.setEnabled(False)
        self.clear_button.setEnabled(False)

        # connect
        self.search_button.clicked.connect(self.handle_search)
        self.create_button.clicked.connect(self.handle_create)
        # self.update_button.clicked.connect(self.handle_update)
        # self.delete_button.clicked.connect(self.handle_delete)
        self.list_button.clicked.connect(self.handle_list)
        self.clear_button.clicked.connect(self.clear_button_clicked)

        # connect when double clicked
        self.table.doubleClicked.connect(self.handle_blog_double_click)

        # handle text change to enable buttons
        self.text_id.textChanged.connect(self.text_changed)
        self.text_name.textChanged.connect(self.text_changed)
        self.text_url.textChanged.connect(self.text_changed)
        self.text_email.textChanged.connect(self.text_changed)

    # helpers
    def _get_blog_id(self): # get blog ids. return an error if id is invalid
        text = self.text_id.text().strip()
        if not text:
            QMessageBox.warning(self, "Missing ID", "What's the ID...?(・_・;)")
            return None
        if not text.isdigit():
            QMessageBox.critical(self, "That is not a number...(・_・;)", "Blog ID must be a whole number.")
            return None
        return int(text)
    
    def _fill_table(self, blogs): # fill in the tables with blogs
        self.model.removeRows(0, self.model.rowCount())
        for blog in blogs:
            row = [
                QStandardItem(str(blog.id)),
                QStandardItem(blog.name),
                QStandardItem(blog.url),
                QStandardItem(blog.email),
            ]
            for item in row:
                item.setEditable(False)
            self.model.appendRow(row)

    # handlers
    def clear_button_clicked(self): # clear all texts
        self.text_id.setText("")
        self.text_name.setText("")
        self.text_url.setText("")
        self.text_email.setText("")

    def text_changed(self): # signal the buttons to be clickable
        if self.text_id.text() or self.text_name.text():
            self.clear_button.setEnabled(True)
            self.search_button.setEnabled(True)
            # self.delete_button.setEnabled(True)
            # self.update_button.setEnabled(True)
            if self.text_url.text() and self.text_email.text():
                self.create_button.setEnabled(True)

    def handle_search(self):
        blog_id = self._get_blog_id()
        keyword = self.text_name.text().strip()
        
        if blog_id:
            blog = self.controller.search_blog(blog_id)
            if blog is None:
                self._fill_table([])
                QMessageBox.information(self, "Search", "No blog found with that ID")
            else:
                self._fill_table([blog])
            return
        
        if keyword:
            blogs = self.controller.retrieve_blogs(keyword)
            if not blogs:
                QMessageBox.information(self, "Retrieve", "No blogs matched that keyword")
            self._fill_table(blogs)
            return
    
    def handle_create(self): # create a new blog with provided information
        try:
            blog_id = self._get_blog_id()
            name= self.text_name.text().strip()
            url = self.text_url.text().strip()
            email = self.text_email.text().strip()

            self.controller.create_blog(blog_id, name, url, email)
            self.handle_list()
            QMessageBox.information(self, "Create Blog", "So cute! Yay! ☆⌒(≧▽​° )")
        except (IllegalAccessException, IllegalOperationException, ValueError) as e:
            QMessageBox.critical(self, "Create Error. ლ(ಠ_ಠ ლ)", str(e))
    
    def handle_update(self): # update current blog with provided information
        try:
            old_id = self._get_blog_id()
            new_id = old_id
            name = self.text_name.text().strip()
            url = self.text_url.text().strip()
            email = self.text_email.text().strip()

            success = self.controller.update_blog(old_id, new_id, name, url, email)
            if success:
                blog = self.controller.search_blog(new_id)
                if blog: 
                    self._fill_table([blog])
                QMessageBox.information(self, "Updated Blog", "Blog updated successfully! ╮(￣ω￣;)╭")
        except (IllegalAccessException,IllegalOperationException, ValueError) as e:
            QMessageBox.critical(self, "Update Error. ლ(ಠ_ಠ ლ)", str(e))

    def handle_delete(self): # delete current blog
        try:
            blog_id = self._get_blog_id()
            success = self.controller.delete_blog(blog_id)
            if success:
                self.model.removeRows(0, self.model.rowCount())
                QMessageBox.information(self, "Deleted Blog", "Blog's gone. ┐(︶▽︶)┌")
        except (IllegalAccessException, IllegalOperationException, ValueError) as e:
            QMessageBox.critical(self, "Delete Error. ლ(ಠ_ಠ ლ)", str(e))

    def handle_list(self): # list all blogs
        try:
            blogs = self.controller.list_blogs()
            self._fill_table(blogs)
        except IllegalAccessException as e:
            QMessageBox.critical(self, "List Error", str(e))

    def handle_blog_double_click(self): # double click on a blog to set it as current blog and goes to it's posts screen
        index = self.table.selectionModel().currentIndex()
        current_blog_code = int(index.sibling(index.row(), 0).data()) # column 0 for the ID
        self.controller.set_current_blog(current_blog_code)
        self.parent.set_post_widget()
        self.parent.post_gui.fill_blog_info()
