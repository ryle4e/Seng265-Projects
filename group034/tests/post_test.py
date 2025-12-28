from unittest import TestCase
from blogging.post import Post

class PostTest(TestCase):

    def test_equality(self):
        post1 = Post(1, "Starting my journey", "Once upon a time\nThere was a kid...")
        post1a = Post(1, "Starting my journey", "Once upon a time\nThere was a kid...")
        post2 = Post(2, "Continuing my journey", "Along the way...\nThere were challenges.")
        post3 = Post(3, "Finishing my journey", "And that was it.\nEnd of story.")

        self.assertIsNotNone(post1, "post successfully created")
        self.assertTrue(post1 == post1a, "two posts with the same content are equal")
        self.assertFalse(post1 == post2, "two posts with different content are not equal")


    def test_str_and_repr(self):
        post1 = Post(1, "Starting my journey", "Once upon a time")
        self.assertTrue(str(post1) == "code: 1, title: Starting my journey, text: Once upon a time", "test string representation")
        self.assertTrue(repr(post1) == "Post(1, 'Starting my journey', 'Once upon a time')",
            "test __repr__")
