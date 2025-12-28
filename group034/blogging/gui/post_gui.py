from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QGridLayout, QFormLayout, QStackedLayout, QLineEdit, QPlainTextEdit
from PyQt6.QtWidgets import QPushButton, QHBoxLayout, QTableView, QMessageBox, QHeaderView, QDialog, QInputDialog, QDialogButtonBox
from PyQt6.QtCore import pyqtSignal, Qt
from PyQt6.QtGui import QFont, QStandardItemModel, QStandardItem, QIcon
from blogging.exception.illegal_access_exception import IllegalAccessException
from blogging.exception.illegal_operation_exception import IllegalOperationException
from blogging.exception.no_current_blog_exception import NoCurrentBlogException

class PostGUI(QWidget):
    def __init__(self, parent):
        super().__init__()
        self.parent = parent # bloggingGUI
        self.controller = parent.controller

        # blog section
        self.label_blog_id = QLabel("Blog ID:")
        self.label_blog_name = QLabel("Blog Name:")
        self.label_blog_url = QLabel("Blog URL:")
        self.label_blog_email = QLabel("Blog Email:")
        self.blog_id = QLineEdit()
        self.blog_name = QLineEdit()
        self.blog_url = QLineEdit()
        self.blog_email = QLineEdit()

        self.blog_edit_button = QPushButton("Edit blog")
        self.blog_delete_button = QPushButton("Delete blog")
        self.blog_save_button = QPushButton("Save changes")
        self.blog_cancel_edit_button = QPushButton("Cancel changes")

        # post section. update button is in individual post's screen 
        self.search_button = QPushButton("Search post")
        self.search_name_button = QPushButton("Search post by title")
        self.create_button = QPushButton("Create post")
        self.delete_button = QPushButton("Delete")
        self.list_button = QPushButton("List all posts")

        #icons
        self.blog_edit_button.setIcon(QIcon("blogging/gui/assets/edit-button.png"))
        self.blog_save_button.setIcon(QIcon("blogging/gui/assets/update.png"))
        self.blog_cancel_edit_button.setIcon(QIcon("blogging/gui/assets/close.png"))
        self.blog_delete_button.setIcon(QIcon("blogging/gui/assets/trash.png"))

        # post table
        self.table= QTableView()
        self.model = QStandardItemModel(0, 5)
        self.model.setHorizontalHeaderLabels(["ID", "Title", "Text", "Created", "Last Updated"])
        self.table.setModel(self.model)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        # layout
        layout = QVBoxLayout()

        title = QLabel("Your Cute Posts ☆⌒(ゝ。∂)")
        title.setStyleSheet("""
                            color: #df689d;
                            font-size: 20px;
                            font-weight: bold;
                            """)
        layout.addWidget(title)

        # blog info layout
        blog_info_widget = QWidget()
        blog_info_layout = QGridLayout()
        blog_info_widget.setLayout(blog_info_layout)
        blog_info_layout.addWidget(self.label_blog_id, 0, 0)
        blog_info_layout.addWidget(self.blog_id, 0, 1)
        blog_info_layout.addWidget(self.label_blog_name, 0, 2)
        blog_info_layout.addWidget(self.blog_name, 0, 3)
        blog_info_layout.addWidget(self.label_blog_url, 1, 0)
        blog_info_layout.addWidget(self.blog_url, 1, 1)
        blog_info_layout.addWidget(self.label_blog_email, 1, 2)
        blog_info_layout.addWidget(self.blog_email, 1, 3)
        
        # blog operations layout
        self.blog_buttons_widget = QWidget()
        self.blog_buttons_layout = QStackedLayout()
        self.blog_buttons_widget.setLayout(self.blog_buttons_layout)

        blog_ops_widget = QWidget()
        blog_ops_layout = QHBoxLayout()
        blog_ops_widget.setLayout(blog_ops_layout)
        blog_ops_layout.addWidget(self.blog_edit_button)
        blog_ops_layout.addWidget(self.blog_delete_button)

        blog_save_widget = QWidget()
        blog_save_layout = QHBoxLayout()
        blog_save_widget.setLayout(blog_save_layout)
        blog_save_layout.addWidget(self.blog_save_button)
        blog_save_layout.addWidget(self.blog_cancel_edit_button)

        self.blog_buttons_layout.addWidget(blog_ops_widget)
        self.blog_buttons_layout.addWidget(blog_save_widget)

        # post operations layout
        post_buttons_widget = QWidget()
        post_buttons_layout = QHBoxLayout()
        post_buttons_widget.setLayout(post_buttons_layout)
        post_buttons_layout.addWidget(self.search_button)
        post_buttons_layout.addWidget(self.search_name_button)
        post_buttons_layout.addWidget(self.create_button)
        # post_buttons_layout.addWidget(self.update_button)
        post_buttons_layout.addWidget(self.delete_button)
        post_buttons_layout.addWidget(self.list_button)

        layout.addWidget(blog_info_widget)
        layout.addWidget(self.blog_buttons_widget)
        layout.addWidget(post_buttons_widget)
        layout.addWidget(self.table) # post list
        self.set_enable_textboxes(False) # disable textboxes by default
        self.setLayout(layout)

        # blog edit connection
        self.blog_edit_button.clicked.connect(self.handle_blog_edit)
        self.blog_save_button.clicked.connect(self.handle_blog_save)
        self.blog_delete_button.clicked.connect(self.handle_blog_delete)
        self.blog_cancel_edit_button.clicked.connect(self.handle_cancel_blog_edit)

        # post function connection
        self.list_button.clicked.connect(self.handle_list)
        self.search_button.clicked.connect(self.handle_search)
        self.search_name_button.clicked.connect(self.handle_search_name)
        self.create_button.clicked.connect(self.handle_create)
        # self.update_button.clicked.connect(self.handle_update)
        self.delete_button.clicked.connect(self.handle_delete)

        # double clicked on a post -> open individual post dialog
        self.table.doubleClicked.connect(self.handle_double_click)

    def _fill_table(self, posts): # fill the table with posts under the current blog
        self.model.removeRows(0, self.model.rowCount())
        for post in posts:
            row = [
                QStandardItem(str(post.code)),
                QStandardItem(post.title),
                QStandardItem(post.text),
                QStandardItem(str(post.creation)),
                QStandardItem(str(post.update)),
            ]
            for item in row:
                item.setEditable(False)
            self.model.appendRow(row)

    # provide current blog's information that can be updated
    def fill_blog_info(self):
        self.current_blog = self.controller.get_current_blog()
        self.blog_id.setText(str(self.current_blog.id))
        self.blog_name.setText(self.current_blog.name)
        self.blog_url.setText(self.current_blog.url)
        self.blog_email.setText(self.current_blog.email)

    def set_enable_textboxes(self, state): # switch whether the user can edit blog's information or not based on the function being used
        text_items = (self.blog_id, self.blog_name, self.blog_url, self.blog_email)
        for text_box in text_items:
            text_box.setEnabled(state)

    # Blog handlers
    def handle_blog_edit(self): # enable informations to be edited
        self.blog_buttons_layout.setCurrentIndex(1)
        self.set_enable_textboxes(True)

    def handle_blog_save(self): # save blog's updated information
        self.blog_buttons_layout.setCurrentIndex(0)
        self.set_enable_textboxes(False) # after saving, can't edit blog's information
        self.controller.unset_current_blog()
        try:
            self.controller.update_blog(self.current_blog.id, int(self.blog_id.text()), self.blog_name.text(), \
                    self.blog_url.text(), self.blog_email.text())
            QMessageBox.information(self, "Updated Blog", "Blog updated successfully! ╮(￣ω￣;)╭")
        except IllegalOperationException:
            QMessageBox.warning(self, "Blog ID error", "New Blog ID matches existing blog ID")
        self.controller.set_current_blog(int(self.blog_id.text()))
        self.fill_blog_info()

    def handle_blog_delete(self): # delete current blog
        current_blog_id = self.controller.get_current_blog().id
        self.controller.unset_current_blog()
        try:
            self.controller.delete_blog(current_blog_id)
            QMessageBox.information(self, "Deleted Blog", "Blog's gone. ┐(︶▽︶)┌")
        except (IllegalAccessException, IllegalOperationException, ValueError) as e:
            QMessageBox.critical(self, "Delete Error. ლ(ಠ_ಠ ლ)", str(e))
        self.parent.set_blog_widget()

    def handle_cancel_blog_edit(self): # does not save blog's edited information
        self.set_enable_textboxes(False) # text edit disabled
        self.blog_buttons_layout.setCurrentIndex(0)
        self.fill_blog_info()

    # Post handlers
    def handle_search(self): # search by code
        code, ok = QInputDialog.getText(self, "Search Post", "Enter post ID:") # opens a dialog to input code
        if not ok:
            return
        code = code.strip()
        if code:
            if not code.isdigit():
                QMessageBox.warning(self, "Search Error", "That is not a number girl...")
            else:
                code = int(code)
                try:
                    post = self.controller.search_post(code)
                except (IllegalAccessException, NoCurrentBlogException) as e:
                    QMessageBox.critical(self, "Search Error", str(e))
                    return
                
                if post is None: # fill table with nothing because can't find post
                    self._fill_table([])
                    QMessageBox.information(self, "Search", "I got nothing for you ┐( ˘ ､ ˘ )┌")
                else:
                    self._fill_table([post]) # fill table with found post

    def handle_search_name(self): # search by name
        keyword, ok = QInputDialog.getText(self, "Search Posts", "Enter keyword:") # opens a dialog to input name
        if not ok or not keyword.strip():
            return
        
        try:
            posts = self.controller.retrieve_posts(keyword.strip())
        except (IllegalAccessException, NoCurrentBlogException) as e:
            QMessageBox.critical(self, "Search Error", str(e))
            return
        
        if not posts:
            QMessageBox.information(self, "Search", "I got nothing for you ┐( ˘ ､ ˘ )┌")
            self._fill_table([]) # fill table with nothing because can;t find post
        else:
            self._fill_table(posts) # fill table with posts that contain keyword in titles

    def handle_create(self): # create post with titles (text may not be needed immediately)
        title, ok = QInputDialog.getText(self, "Create Cute Post", "Title:")
        if not ok or not title.strip(): # has to have a title
            return
        
        text, ok2 = QInputDialog.getText(self, "Create Cute Post", "Text:")
        if not ok2:
            return
        
        try:
            post = self.controller.create_post(title.strip(), text.strip())
            QMessageBox.information(self, "Create Post", f"So cutee!! Post #{post.code} created! ٩(♡ε♡)۶")
            self.handle_list()
        except (IllegalAccessException, NoCurrentBlogException, IllegalOperationException, ValueError) as e:
            QMessageBox.critical(self, "Create Error", str(e))
            return
        
    def handle_list(self):
        self.current_blog = self.controller.get_current_blog()
        posts = self.current_blog.list_posts()
        self._fill_table(posts)
        pass

    # def handle_update(self):
    #     index = self.table.selectionMode().currentIndex()
    #     if not index.isValid():
    #         QMessageBox.warning(self, "Update", "Which one...? (-_-;)・・・")
    #         return
    #     self.handle_double_click(index)

    def handle_delete(self): # delete chosen post
        index = self.table.selectionMode().currentIndex()
        if not index.isValid():
            QMessageBox.warning(self, "Delete", "Which one...? (-_-;)・・・")
        
        code_item = self.model.item(index.row(), 0)
        
        try:
            code = int(code_item.text())
        except ValueError:
            return
        
        self._delete_post(code)
        
    def handle_double_click(self, index): # when double click on a post, opens it. here use can update or delete post.
        row = index.row()
        code_item = self.model.item(row, 0)
        if code_item is None:
            return
        
        try:
            code = int(code_item.text())
        except ValueError:
            return
        
        try:
            post = self.controller.search_post(code)
        except (IllegalAccessException, NoCurrentBlogException) as e:
            QMessageBox.critical(self, "Error", str(e))
            return
        
        dialog = SinglePostDialog(post, self) # opens a new dialog containing post title and text
        result = dialog.exec()

        if result == QDialog.DialogCode.Accepted:
            if dialog.want_delete:
                self._delete_post(post.code) # delete current post
            else:
                new_title = dialog.title_edit.text().strip()
                new_text = dialog.text_edit.toPlainText().strip()
                self._update_post(post.code, new_title, new_text) # update current post
    
    # helpers for current post operations
    def _update_post(self, code, title, text): # update post inside its dialog
        if not title: # posts have to have titles, but texts can be empty
            QMessageBox.warning(self, "Update Error", "Where's my title!! (」°ロ°)」")
            return
        
        try:
            success = self.controller.update_post(code, title=title, text=text)
            if success:
                QMessageBox.information(self, "Update Post", "It's even cuter!!ヽ(>∀<☆)ノ")
                self.handle_list()
            else:
                QMessageBox.warnning(self, "Update Post", "I can't update this.")
        except (IllegalAccessException, NoCurrentBlogException, IllegalOperationException) as e:
            QMessageBox.critical(self, "Update Error", str(e))
            return
    
    def _delete_post(self, code): # delete current post
        reply = QMessageBox.question(self, "Delete Post", "Letting it go? _:(´ཀ`」 ∠):_", QMessageBox.StandardButton.Yes, QMessageBox.StandardButton.No)
        if reply != QMessageBox.StandardButton.Yes:
            return # if user clicks on No, stop the process
        
        try:
            success = self.controller.delete_post(code) # delete if Yes is clicked
            if success:
                QMessageBox.information(self, "Delete Post", "Post is GONE. _:(´ཀ`」 ∠):_")
                self.handle_list()
            else:
                QMessageBox.warning(self, "Delete Post", "Heh. I'm keeping it.")
        except (IllegalAccessException, NoCurrentBlogException, IllegalOperationException) as e:
            QMessageBox.critical(self, "Delete Error", str(e))
            return
        


"""Dialog to edit/delete a single post"""
class SinglePostDialog(QDialog):
    def __init__(self, post, parent):
        super().__init__(parent)
        self.post = post
        self.want_delete = False

        self.setWindowTitle(f"Post #{post.code}")

        layout = QVBoxLayout()
        form = QFormLayout()

        self.title_edit = QLineEdit(post.title)
        self.text_edit = QPlainTextEdit(post.text)

        form.addRow("Title:", self.title_edit)
        form.addRow("Text:", self.text_edit)

        layout.addLayout(form)

        button_box = QDialogButtonBox()
        self.save_button = QPushButton("Save")
        self.delete_button = QPushButton("Delete")
        self.cancel_button = QPushButton("Cancel")

        button_box.addButton(self.save_button, QDialogButtonBox.ButtonRole.AcceptRole)
        button_box.addButton(self.delete_button, QDialogButtonBox.ButtonRole.DestructiveRole)
        button_box.addButton(self.cancel_button, QDialogButtonBox.ButtonRole.RejectRole)

        layout.addWidget(button_box)
        self.setLayout(layout)

        # buttons to accept, reject saving or deleting the post
        self.save_button.clicked.connect(self.accept)
        self.cancel_button.clicked.connect(self.reject)
        self.delete_button.clicked.connect(self._delete_clicked)

    def _delete_clicked(self): # helper for post deletion
        self.want_delete = True
        self.accept()
