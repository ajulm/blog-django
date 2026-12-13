from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Post

IMG = SimpleUploadedFile("a.gif", b"GIF89a\x01\x00\x01\x00\x00\x00\x00;", "image/gif")


def make(title, **kw):
    return Post.objects.create(
        title=title, description="d", content="<p>c</p>", featured_image=IMG, **kw
    )


@override_settings(MEDIA_ROOT="/tmp/blog-test-media")
class PostTests(TestCase):
    def test_slug_unique_and_fallback(self):
        a, b, c = make("Hello World"), make("Hello World"), make("!!!")
        self.assertEqual((a.slug, b.slug), ("hello-world", "hello-world-2"))
        self.assertTrue(c.slug)  # non-sluggable title gets a random slug

    def test_slug_stable_on_resave(self):
        a = make("Hello")
        a.save()
        self.assertEqual(a.slug, "hello")

    def test_list_newest_first_and_empty(self):
        self.assertContains(self.client.get(reverse("post_list")), "No posts yet.")
        make("Old")
        make("New")
        titles = [p.title for p in self.client.get(reverse("post_list")).context["posts"]]
        self.assertEqual(titles, ["New", "Old"])

    def test_detail_and_404(self):
        make("Hello")
        self.assertEqual(self.client.get(reverse("post_detail", args=["hello"])).status_code, 200)
        self.assertEqual(self.client.get(reverse("post_detail", args=["nope"])).status_code, 404)
