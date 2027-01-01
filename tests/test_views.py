from cms.test_utils.testcases import CMSTestCase
from cms.utils.urlutils import admin_reverse

from .utils.factories import SnippetWithVersionFactory


class PreviewViewTestCase(CMSTestCase):
    def setUp(self):
        self.snippet = SnippetWithVersionFactory(html="<h1>Test Title</h1><br><p>Test paragraph</p>")
        self.user = self.get_superuser()

    def test_preview_renders_html(self):
        """
        Check that our snippet HTML is rendered, unescaped, on the page
        """
        preview_url = admin_reverse(
            "djangocms_snippet_snippet_preview",
            kwargs={"snippet_id": self.snippet.id},
        )
        with self.login_user_context(self.user):
            response = self.client.get(preview_url)

        self.assertEqual(self.snippet.html, "<h1>Test Title</h1><br><p>Test paragraph</p>")
        self.assertEqual(response.status_code, 200)
        # Removing html escaping, means the content  is rendered including the tags on the page, but also means that
        # the response will contain character entity references.
        self.assertContains(response, "&lt;h1&gt;Test Title&lt;/h1&gt;&lt;br&gt;&lt;p&gt;Test paragraph&lt;/p&gt;")

    def test_preview_raises_302_no_snippet(self):
        """
        With no Snippet to preview, a 302 will be raised and the user will be redirected to the admin
        """
        preview_url = admin_reverse(
            "djangocms_snippet_snippet_preview",
            kwargs={"snippet_id": 999},  # Non existent PK!
        )
        with self.login_user_context(self.user):
            response = self.client.get(preview_url)

        self.assertEqual(response.status_code, 302)

    def test_preview_requires_view_or_change_permission(self):
        """
        Staff users without view or change permission for snippets must not be able to read a snippet
        through the preview endpoint
        """
        preview_url = admin_reverse(
            "djangocms_snippet_snippet_preview",
            kwargs={"snippet_id": self.snippet.id},
        )
        staff_user = self.get_staff_user_with_no_permissions()

        with self.login_user_context(staff_user):
            response = self.client.get(preview_url)

        self.assertEqual(response.status_code, 403)

    def test_preview_allowed_with_view_permission(self):
        """
        Staff users with only the view permission can use the preview endpoint
        """
        preview_url = admin_reverse(
            "djangocms_snippet_snippet_preview",
            kwargs={"snippet_id": self.snippet.id},
        )
        staff_user = self.get_staff_user_with_no_permissions()
        self.add_permission(staff_user, "view_snippet")

        with self.login_user_context(staff_user):
            response = self.client.get(preview_url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "&lt;h1&gt;Test Title&lt;/h1&gt;")
