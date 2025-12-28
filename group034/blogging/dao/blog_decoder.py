from json import JSONDecoder
from ..blog import Blog

class BlogDecoder(JSONDecoder):
    def __init__(self, *args, **kwargs):
        # inherit jsondecoder using our object_hook
        super().__init__(object_hook=self.object_hook, *args, **kwargs)

    def object_hook(self, dct):
        # convert dictionary back into Blog object
        if '__type__' in dct and dct['__type__'] == 'Blog':
            return Blog(dct['id'], dct['name'], dct['url'], dct['email'])
        return dct