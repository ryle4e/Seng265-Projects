from unittest import TestCase
from blogging.blog import Blog
from blogging.post import Post

class BlogTest(TestCase):

    def test_equality(self):
        blog1 = Blog(1111114444, "Short Journey", "short_journey", "short.journey@gmail.com")
        blog1a = Blog(1111114444, "Short Journey", "short_journey", "short.journey@gmail.com")
        blog2 = Blog(1111115555, "Long Journey", "long_journey", "long.journey@gmail.com")
        blog3 = Blog(1111112000, "Long Trip", "long_trip", "long.trip@gmail.com")

        post1 = Post(1, "Starting my journey", "Once upon a time\nThere was a kid...")
        post1a = Post(1, "Starting my journey", "Once upon a time\nThere was a kid...")
        post2 = Post(2, "Continuing my journey", "Along the way...\nThere were challenges.")
        post3 = Post(3, "Finishing my journey", "And that was it.\nEnd of story.")

        self.assertEqual(blog1, blog1a, "blog with same fields should be equal")
        self.assertNotEqual(blog1, blog2, "blog with different fields should not be equal")

    def test_str_and_repr(self):
        blog1 = Blog(1111114444, "Short Journey", "short_journey", "short.journey@gmail.com")

        self.assertTrue(str(blog1) == "1111114444: Short Journey, short_journey, short.journey@gmail.com", "testing string representation")
        self.assertTrue(repr(blog1) == "Blog(1111114444, 'Short Journey', 'short_journey', 'short.journey@gmail.com')", "testing __repr__")


    def test_create_get_post(self):
        blog1 = Blog(1111114444, "Short Journey", "short_journey", "short.journey@gmail.com")
        post1 = Post(1, "Starting my journey", "Once upon a time\nThere was a kid...")

        created_post = blog1.create_post("Starting my journey", "Once upon a time\nThere was a kid...")
        self.assertEqual(created_post, post1, "created post should be the same as post1")

        self.assertEqual(blog1.get_post(1), post1, "inserted post should be the same as post1")


    def test_update_post(self):
        blog1 = Blog(1111114444, "Short Journey", "short_journey", "short.journey@gmail.com")
        post1 = Post(1, "Starting my journey", "Once upon a time\nThere was a kid...")
        post1a = Post(1, "a", "b")

        blog1.create_post("Starting my journey", "Once upon a time\nThere was a kid...")
        self.assertTrue(blog1.update_post(1, "a", "b"), "post update successful")
        self.assertEqual(blog1.get_post(1), post1a, "updated post should have the same content as post 1a")


    def test_delete_post(self):
        blog1 = Blog(1111114444, "Short Journey", "short_journey", "short.journey@gmail.com")
        post1 = Post(1, "Starting my journey", "Once upon a time\nThere was a kid...")

        blog1.create_post("Starting my journey", "Once upon a time\nThere was a kid...")
        self.assertTrue(blog1.delete_post(1), "post deletion successful")
        self.assertIsNone(blog1.get_post(1), "post no longer in blog")


    def test_list_posts(self):
        blog1 = Blog(1111114444, "Short Journey", "short_journey", "short.journey@gmail.com")

        post1 = Post(1, "wfy1tn", "nwyuftn")
        post2 = Post(2, "wfy2tn", "nwyuftn")
        post3 = Post(3, "wfy3tn", "nwyuftn")

        blog1.create_post("wfy1tn", "nwyuftn")
        self.assertEqual(1, len(blog1.list_posts()), "post list size test 1")
        blog1.create_post("wfy2tn", "nwyuftn")
        blog1.create_post("wfy3tn", "nwyuftn")
        self.assertEqual(3, len(blog1.list_posts()), "post list size test 2")

        blist = blog1.list_posts()
        self.assertEqual(blist[0], post3, "post 3 is the same as first post in list")
        self.assertEqual(blist[1], post2, "post 2 is the same as second post in list")
        self.assertEqual(blist[2], post1, "post 1 is the same as third post in list")


    def test_search_post(self):
        blog1 = Blog(1111114444, "Short Journey", "short_journey", "short.journey@gmail.com")

        post1 = Post(1, "Starting my journey", "Once upon a time\nThere was a kid...")
        post2 = Post(2, "Continuing my journey", "Along the way...\nThere were challenges.")
        post3 = Post(3, "Finishing my journey", "And that was it.\nEnd of story.")

        blog1.create_post("Starting my journey", "Once upon a time\nThere was a kid...")
        blog1.create_post("Continuing my journey", "Along the way...\nThere were challenges.")
        blog1.create_post("Finishing my journey", "And that was it.\nEnd of story.")

        result1 = blog1.search_posts("there")
        self.assertEqual(2, len(result1), "search should return two results")
        self.assertEqual(result1[0], post1, "first result should be post1")
        self.assertEqual(result1[1], post2, "second result should be post2")
