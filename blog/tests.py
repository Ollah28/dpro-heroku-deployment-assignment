from django.test import TestCase
from django.urls import reverse

from .models import Article


class BlogCrudTests(TestCase):
    def test_complete_article_crud_flow(self):
        create_response = self.client.post(
            reverse("create"),
            {"title": "Deployment notes", "content": "The application is ready."},
        )
        self.assertRedirects(create_response, reverse("index"))

        article = Article.objects.get()
        self.assertContains(self.client.get(reverse("index")), "Deployment notes")
        self.assertContains(
            self.client.get(reverse("detail", args=[article.pk])),
            "The application is ready.",
        )

        edit_response = self.client.post(
            reverse("edit", args=[article.pk]),
            {"title": "Production notes", "content": "Deployment verified."},
        )
        self.assertRedirects(edit_response, reverse("detail", args=[article.pk]))
        article.refresh_from_db()
        self.assertEqual(article.title, "Production notes")

        delete_response = self.client.post(reverse("delete", args=[article.pk]))
        self.assertRedirects(delete_response, reverse("index"))
        self.assertFalse(Article.objects.exists())
