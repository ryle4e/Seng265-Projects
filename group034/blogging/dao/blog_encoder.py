from json import JSONEncoder
from ..blog import Blog

class BlogEncoder(JSONEncoder):
    def default(self, obj):
        # if object is a Blog, return a dictionary representation
        if isinstance(obj, Blog):
            return {"__type__": "Blog", \
                    "id": obj.id, \
                    "name": obj.name, \
                    "url": obj.url, \
                    "email": obj.email \
            }
        # otherwise, use the default encoder
        return super().default(obj)