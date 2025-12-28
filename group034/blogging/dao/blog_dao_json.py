import os, json
from ..blog import Blog
from ..configuration import Configuration
from .blog_dao import BlogDAO
from ..exception.illegal_operation_exception import IllegalOperationException
from .blog_encoder import BlogEncoder
from .blog_decoder import BlogDecoder

class BlogDAOJSON(BlogDAO):
    def __init__(self):
        self.blogs = {} # blogs dictionary with id keys
        self.autosave = Configuration.autosave

        # if autosave is enables, load blogs from blogs.json
        if self.autosave:
            self._load()

    # return the blog with given id, or None if not found
    def search_blog(self, key):
        return self.blogs.get(key)

    # create a new blog, raise exception if id already exists
    def create_blog(self, blog):
        if blog.id in self.blogs:
            raise IllegalOperationException()

        self.blogs[blog.id] = blog # add to in-memory dictionary

        # save if autosave is on
        if self.autosave:
            self._save()

        return blog

    # return all blogs with names containing search_string
    def retrieve_blogs(self, search_string):
        q = search_string.lower() # in case its case sensitive
        retrieved = []

        for blog in self.blogs.values():
            if q in blog.name.lower():
                retrieved.append(blog)

        retrieved.sort(key=lambda x: x.id) # sort the list based on id
        return retrieved

    # update an existing blog, raise exception if id conflicts or not found
    def update_blog(self, key, blog):
        old_id = key
        new_id = blog.id

        if old_id not in self.blogs:
            raise IllegalOperationException()
        if old_id in self.blogs and new_id in self.blogs: # ensure new id does not already exist
            if old_id == new_id:
                pass
            else:
                raise IllegalOperationException()
        if old_id != new_id: # remove old id if different from new id
            self.blogs.pop(old_id)

        self.blogs[new_id] = blog # replace with new blog

        if self.autosave:
            self._save()

        return True

    # delete a blog by id, raise exception if not found
    def delete_blog(self, key):
        if len(self.blogs) == 0:
            raise IllegalOperationException()
        if key not in self.blogs:
            raise IllegalOperationException()

        self.blogs.pop(key)

        if self.autosave:
            self._save()

        return True

    # return all blogs as a list
    def list_blogs(self):
        return list(self.blogs.values())

    # save all blogs to blogs.json. each blog is written as one json line using BlogEncoder
    def _save(self):
        with open(Configuration.blogs_file, "w", encoding="utf-8") as file:
            for blog in self.blogs.values():
                json_str = json.dumps(blog, cls=BlogEncoder)
                file.write(json_str + "\n")

    # load blogs from blogs.json if exists. each line is decoded into a Blog object using BlogDecoder
    def _load(self):
        if not os.path.exists(Configuration.blogs_file):
            return

        if self.autosave and os.path.exists(Configuration.blogs_file):
            with open(Configuration.blogs_file, "r", encoding="utf-8") as file:
                for line in file:
                    line = line.strip()
                    blog = json.loads(line, cls=BlogDecoder)
                    self.blogs[blog.id] = blog
