import inspect
import re
import types
import unittest
from urllib.parse import unquote

import Clouds_Coder as cc

PAGES = {
    "web-agent": ("INDEX_HTML", ("brand",)),
    "admin": ("ADMIN_INDEX_HTML", ("header",)),
    "skills-studio": ("STUDIO_INDEX_HTML", ("header",)),
    "rag-admin": ("RAG_ADMIN_INDEX_HTML", ("header",)),
    "code-admin": ("CODE_ADMIN_INDEX_HTML", ("header",)),
    "ide": ("IDE_INDEX_HTML", ("auth", "title")),
}
MARK = re.compile(r"<svg class='cc-service-logo' data-service='([a-z-]+)' data-uid='([a-z0-9-]+)'")
FAVICON = re.compile(r'<link rel="icon" type="image/svg\+xml" href="data:image/svg\+xml,([^"]*)">')


def page_marks(html: str) -> list:
    """Service and uid of each inline mark, without the one inside the favicon."""
    return MARK.findall(FAVICON.sub("", html))


class ServiceLogoTests(unittest.TestCase):
    def test_every_service_has_a_distinct_mark(self):
        expected = {"web-agent", "admin", "skills-studio", "rag-admin", "code-admin", "mcp-service", "ide", "collaboration"}
        self.assertEqual(set(cc.SERVICE_LOGOS), expected)
        self.assertEqual(len({logo["colors"] for logo in cc.SERVICE_LOGOS.values()}), len(expected))
        self.assertEqual(len({logo["glyph"] for logo in cc.SERVICE_LOGOS.values()}), len(expected))
        for service in expected:
            with self.subTest(service=service):
                svg = cc.service_logo_svg(service, 24, "x")
                self.assertIn(f"id='cc-logo-{service}-x'", svg)
                self.assertIn(f"fill='url(#cc-logo-{service}-x)'", svg)
                self.assertIn("width='24' height='24'", svg)
                link = cc.service_favicon_link(service)
                data = FAVICON.fullmatch(link).group(1)
                # A raw '#' would end the data URI at the first gradient reference.
                self.assertNotIn("#", data)
                self.assertNotIn('"', data)
                self.assertEqual(unquote(data), cc.service_logo_svg(service, 32, "favicon"))

    def test_each_page_carries_its_own_favicon_and_marks(self):
        for service, (name, uids) in PAGES.items():
            with self.subTest(page=name):
                html = getattr(cc, name)
                self.assertNotIn("<!--cc-", html)
                favicons = FAVICON.findall(html)
                self.assertEqual(len(favicons), 1)
                self.assertIn(f"data-service='{service}'", unquote(favicons[0]))
                self.assertEqual(page_marks(html), [(service, uid) for uid in uids])
                self.assertLess(html.index("<link rel=\"icon\""), html.index("</head>"))

    def test_secondary_pages_use_their_service_mark(self):
        self.assertEqual(page_marks(cc.SKILLS_INDEX_HTML), [("skills-studio", "header")])
        self.assertEqual(page_marks(cc.ADMIN_SKILLS_REVIEW_HTML), [("admin", "header")])
        # The legacy skills page rewrites its h1 text, so the mark sits outside it.
        self.assertNotRegex(cc.SKILLS_INDEX_HTML, r"<h1><svg class='cc-service-logo'")

    def test_collaboration_reuses_the_ide_page_with_its_own_mark(self):
        html = cc.rebrand_service_logos(cc.IDE_INDEX_HTML, "collaboration")
        self.assertEqual(page_marks(html), [("collaboration", "auth"), ("collaboration", "title")])
        favicons = FAVICON.findall(html)
        self.assertEqual(len(favicons), 1)
        self.assertNotIn("#", favicons[0])
        self.assertIn("data-service='collaboration'", unquote(favicons[0]))
        self.assertNotIn("data-service='ide'", html)
        route = inspect.getsource(cc.CollaborationHandler.do_GET)
        self.assertIn('rebrand_service_logos(self.app.web_ui_ide_index_html(), "collaboration")', route)

    def test_mcp_status_page_has_its_mark(self):
        handler = cc.McpServiceHandler.__new__(cc.McpServiceHandler)
        handler._mgr = types.MethodType(lambda self: None, handler)
        html = handler._status_html()
        self.assertEqual(page_marks(html), [("mcp-service", "header")])
        self.assertEqual(len(FAVICON.findall(html)), 1)


if __name__ == "__main__":
    unittest.main()
