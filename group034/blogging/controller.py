import os
import hashlib
from .blog import Blog
from .dao.blog_dao_json import BlogDAOJSON
from .configuration import Configuration
from .exception.invalid_login_exception import InvalidLoginException
from .exception.duplicate_login_exception import DuplicateLoginException
from .exception.invalid_logout_exception import InvalidLogoutException
from .exception.illegal_access_exception import IllegalAccessException
from .exception.illegal_operation_exception import IllegalOperationException
from .exception.no_current_blog_exception import NoCurrentBlogException

class Controller:
    def __init__(self):
        self.autosave = Configuration.autosave

        self.users = {}
        self._load_users()

        self.is_logged_in = False # log-in status
        self.current_user = None
        self.current_blog = None
        self.current_blog_id = -1 # initially invalid id

        # DAO class for persistence
        self.blog_dao = BlogDAOJSON()

    def get_password_hash(self, password):
        encoded_password = password.encode("utf-8")
        hash_object = hashlib.sha256(encoded_password)
        hex_dig = hash_object.hexdigest()
        return hex_dig

    def login(self, username: str = "", password: str = ""):
        if self.current_user:
            raise DuplicateLoginException()
        if self.is_logged_in:
            raise DuplicateLoginException()

        hash = self.get_password_hash(password)
        if username not in self.users or self.users[username] != hash:
            raise InvalidLoginException()

        if username in self.users and self.users[username] == hash:
                self.is_logged_in = True
                self.current_user = username
                return True

        # if incorrect password
        return False

    def logout(self):
        if not self.is_logged_in:
            raise InvalidLogoutException()

        self.current_user = None # probably not necessary
        self.is_logged_in = False
        return True

    # =========BLOG RELATED==========
    def create_blog(self, id: int, name: str, url: str, email: str):
        if not self.is_logged_in:
            raise IllegalAccessException()
        if self.blog_dao.search_blog(id) is not None:
            raise IllegalOperationException()

        new_blog = Blog(id, name, url, email)
        return self.blog_dao.create_blog(new_blog)

    # search for blog by id
    def search_blog(self, id: int):
        if not self.is_logged_in:
            raise IllegalAccessException()

        return self.blog_dao.search_blog(id)

    # get a sorted based on id list of blogs that contain certain keywords
    def retrieve_blogs(self, keyword: str):
        if not self.is_logged_in:
            raise IllegalAccessException()

        return self.blog_dao.retrieve_blogs(keyword)

    # update blog with provided changes, what stays the same stays the same.
    def update_blog(self, old_id: int, new_id: int, name: str, url: str, email: str):
        if not self.is_logged_in:
            raise IllegalAccessException()
        if old_id == self.current_blog_id:
            raise IllegalOperationException()

        new_blog = Blog(new_id, name, url, email)

        return self.blog_dao.update_blog(old_id, new_blog)

    # deteles blog from blog list, return True if success
    def delete_blog(self, id):
        if not self.is_logged_in:
            raise IllegalAccessException()
        if id == self.current_blog_id:
            raise IllegalOperationException()

        return self.blog_dao.delete_blog(id)

    # returns list of blogs from the blog dictionary
    def list_blogs(self):
        if not self.is_logged_in:
            raise IllegalAccessException()

        return self.blog_dao.list_blogs()

    # set current blog id to the provided id
    def set_current_blog(self, id: int):
        if not self.is_logged_in:
            raise IllegalAccessException()
        if self.blog_dao.search_blog(id) is None:
            raise IllegalOperationException()

        self.current_blog_id = id

    # returns the id of the current blog
    def get_current_blog(self):
        if not self.is_logged_in:
            raise IllegalAccessException()

        return self.blog_dao.search_blog(self.current_blog_id)

    # sets current blog id to an invalid id
    def unset_current_blog(self):
        if not self.is_logged_in:
            raise IllegalAccessException()

        self.current_blog_id = -1

    # ========POST RELATED=========
    # create a post with given title and text and add it to current blog's collection
    def create_post(self, title, text):
        if not self.is_logged_in:
            raise IllegalAccessException()

        blog = self.get_current_blog()
        if blog is None:
            raise NoCurrentBlogException()
        return blog.create_post(title, text)

    # returns list of posts inside current blog
    def list_posts(self):
        if not self.is_logged_in:
            raise IllegalAccessException()

        blog = self.get_current_blog()
        if blog is None:
            raise NoCurrentBlogException()
        return blog.list_posts()

    # returns list of posts from current blog that matches the given query
    def retrieve_posts(self, query):
        if not self.is_logged_in:
            raise IllegalAccessException()

        blog = self.get_current_blog()
        if blog is None:
            raise NoCurrentBlogException()
        return blog.retrieve_posts(query)

    # returns post from current blog that matches the post id
    def search_post(self, code: int):
        if not self.is_logged_in:
            raise IllegalAccessException()

        blog = self.get_current_blog()
        if blog is None:
            raise NoCurrentBlogException()
        return blog.search_post(code)

    # update content of post from current blog to given title and text
    def update_post(self, code, title = None, text = None):
        if not self.is_logged_in:
            raise IllegalAccessException()

        blog = self.get_current_blog()
        if blog is None:
            raise NoCurrentBlogException()
        return blog.update_post(code, title=title, text=text)

    # remove post with given code from the current blog
    def delete_post(self, code):
        if not self.is_logged_in:
            raise IllegalAccessException()

        blog = self.get_current_blog()
        if blog is None:
            raise NoCurrentBlogException()
        return blog.delete_post(code)

    # loads users from file for real time persistent data
    def _load_users(self):
        if not os.path.exists(Configuration.users_file): # check if the file exists
            return
        with open(Configuration.users_file, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 2:
                    username, password_hash = parts
                    self.users[username] = password_hash
