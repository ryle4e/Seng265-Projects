from pickle import load, dump
from .post_dao import PostDAO
from ..configuration import Configuration

class PostDAOPickle(PostDAO):
    # initialize a PostDAO that persists posts using pickle module. each blog gets its own file, named by blog.id + records_extension
    def __init__(self, parent):
        self.autosave = Configuration.autosave

        # path and extensionfor post record files
        self.records_path = Configuration.records_path
        self.records_extension = Configuration.records_extension

        # parent blog object (used to determine file path and next post code)
        self.parent = parent

        # file path for this blog's posts
        self.file_path = self.records_path + "/"\
            + str(self.parent.id) + self.records_extension

        # in-memory dictionary of posts. key = post.code, value = Post object
        self.posts = {}

        # if autosaveis enabled, load posts from file
        if self.autosave:
            self._load()
            # if posts exist, update parent's next_post_code to continue numbering
            if len(self.posts) > 0:
                highest_key = sorted(self.posts.keys())[-1]
                self.parent._next_post_code = highest_key + 1

    # look up a post by its unique code. return None if not found
    def search_post(self, key):
        return self.posts.get(key)

    # add a new post to the dictionary and persist if autosave is enabled
    def create_post(self, post):
        self.posts[post.code] = post
        if self.autosave:
            self._save()
        return post

    # find all posts with title or texts containing the search string
    def retrieve_posts(self, search_string):
        q = search_string.lower()
        result = []

        for post in self.posts.values():
            if q in post.title.lower() or q in post.text.lower():
                result.append(post)

        result.sort(key = lambda p: p.code) # sort result by post.code
        return result

    # update the title and text of an existing post. return True if updated, False if not found
    def update_post(self, key, new_title, new_text):
        post = self.search_post(key)
        if post is None:
            return False
        post.update_content(title = new_title, text = new_text)
        if self.autosave:
            self._save()
        return True

    # delete a post by its code. return True if deleted, False if not found
    def delete_post(self, key):
        if key in self.posts:
            del self.posts[key]
            if self.autosave:
                self._save()
            return True
        return False

    # return all posts sorted by code in descending order
    def list_posts(self):
        keys = sorted(self.posts.keys(), reverse=True)
        post_list = []
        for k in keys:
            post_list.append(self.posts[k])
        return post_list

    # load posts from the pickle file if it exists. if the file is missing, start with an empty dictionary
    def _load(self):
        try:
            with open(self.file_path, "rb") as file:
                self.posts = load(file)
        except FileNotFoundError:
            return

    # save all posts to the pickle file. overwrites the file with the current posts dictionary
    def _save(self):
        with open(self.file_path, "wb") as file:
            dump(self.posts, file)
