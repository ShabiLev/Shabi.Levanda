from html.parser import HTMLParser
from pathlib import Path
import pytest
from axe_playwright_python.sync_playwright import Axe

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "https://shabilev.github.io/shabi-agent-platform/",
    "https://github.com/ShabiLev/shabi-agent-platform",
    "https://github.com/ShabiLev/shabi-agent-platform/releases/tag/v0.4.0-preview.1",
    "https://github.com/ShabiLev/shabi-agent-platform/blob/90b1605306e16fca7bdb759ba2164d1cf29ca3f1/docs/public/QUICKSTARTS.md",
    "https://www.youtube.com/watch?v=zka149qXBEA",
    "https://www.youtube.com/watch?v=rf7qpKNVTPQ",
    "https://www.linkedin.com/feed/update/urn:li:ugcPost:7534548562391756800",
    "https://www.linkedin.com/feed/update/urn:li:ugcPost:7536314572907888640",
    "https://www.linkedin.com/feed/update/urn:li:share:7543965024634109953/",
    "https://github.com/DeepNeuron/open-recursion/pull/475",
    "https://www.linkedin.com/in/shabi-levanda/",
    "https://youtube.com/@shabi23179",
    "https://github.com/ShabiLev",
}

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.external = []
    def handle_starttag(self, tag, attributes):
        a = dict(attributes)
        if tag == "a" and "hub-link" in a.get("class", "").split():
            self.external.append(a)

@pytest.mark.static
@pytest.mark.parametrize("path,lang,dir", [
    ("projects/links/index.html", "en", "ltr"),
    ("he/projects/links/index.html", "he", "rtl"),
])
def test_hub_exact_allowlist_and_language(path, lang, dir):
    content = (ROOT / path).read_text(encoding="utf-8")
    assert f'<html lang="{lang}" dir="{dir}">' in content
    parser = Links()
    parser.feed(content)
    assert len(parser.external) == len(EXPECTED)
    assert {a["href"] for a in parser.external} == EXPECTED
    assert all(a["target"] == "_blank" and {"noopener","noreferrer"} <= set(a["rel"].split()) for a in parser.external)

@pytest.mark.browser
@pytest.mark.parametrize("path,hub,lang,dir", [
    ("/","/projects/links/","en","ltr"),
    ("/he/","/he/projects/links/","he","rtl"),
])
@pytest.mark.parametrize("width,height",[(320,720),(390,844),(1280,900)])
def test_hub_navigation_and_responsive_layout(browser, portfolio_base_url, path, hub, lang, dir, width, height):
    page = browser.new_page(viewport={"width":width,"height":height})
    errors=[]
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(f"{portfolio_base_url}{path}",wait_until="networkidle")
    page.locator(".hero-links .hub-home-link").click()
    assert page.url == f"{portfolio_base_url}{hub}"
    assert page.locator("html").get_attribute("lang") == lang
    assert page.locator("html").get_attribute("dir") == dir
    assert page.locator(".hub-link").count() == len(EXPECTED)
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    assert page.locator("h1").count() == 1
    assert page.locator("#main-content").get_attribute("tabindex") == "-1"
    page.keyboard.press("Tab")
    assert page.evaluate("document.activeElement.getAttribute('href')") == "#main-content"
    page.keyboard.press("Enter")
    assert page.evaluate("document.activeElement.id") == "main-content"
    other = "he" if lang == "en" else "en"
    other_route = "/he/projects/links/" if lang == "en" else "/projects/links/"
    page.locator(f'.language-switch a[lang="{other}"]').click()
    assert page.url.removesuffix("index.html").rstrip("/") == f"{portfolio_base_url}{other_route}".rstrip("/")
    page.locator(f'.language-switch a[lang="{lang}"]').click()
    assert page.locator("html").get_attribute("lang") == lang
    assert not errors
    # Use the same accessibility engine as the existing release suite.
    result = Axe().run(page, options={"runOnly":{"type":"tag","values":["wcag2a","wcag2aa","wcag21a","wcag21aa","wcag22aa"]},"resultTypes":["violations"]})
    assert result.violations_count == 0, result.generate_report()
    page.locator(".hub-header .hub-home-link").click()
    assert page.url == f"{portfolio_base_url}{path}index.html"
    page.close()


@pytest.mark.static
@pytest.mark.parametrize("path", ["index.html", "he/index.html"])
def test_preview_cta_and_separate_reference(path):
    content = (ROOT / path).read_text(encoding="utf-8")
    assert 'class="button button-primary" href="https://shabilev.github.io/shabi-agent-platform/"' in content
    assert 'href="projects/links/"' in content
    assert 'https://github.com/ShabiLev/agentic-engineering-platform' in content


@pytest.mark.static
@pytest.mark.parametrize("path", ["projects/links/index.html", "he/projects/links/index.html"])
def test_external_research_is_distinct_from_adoption(path):
    content = (ROOT / path).read_text(encoding="utf-8")
    assert 'id="hub-community"' in content
    assert 'PR #475' in content or 'PR חיצוני #475' in content
    assert ('Synthetic research only' in content and 'not a Hermes integration or platform adoption' in content) or ('מחקר סינתטי בלבד' in content and 'לא שילוב ב־Hermes ולא אימוץ הפלטפורמה' in content)
