"""The lessons and resource pages on the Activities tab."""
import re
import urllib.request

import pytest
from conftest import show_tab

LESSONS = ["/blockchain-lesson/", "/color-psychology/"]
RESOURCES = ["/wireframing/", "/zoom-backgrounds/", "/bootstrap-templates/"]


def test_every_activity_tile_opens_a_real_page(page, base_url):
    page.goto(f"{base_url}/")
    show_tab(page, "activities")
    hrefs = page.eval_on_selector_all("#activities .tile", "els => els.map(e => e.getAttribute('href'))")
    assert len(hrefs) == 11
    for path in LESSONS + RESOURCES:
        assert path in hrefs
    for href in hrefs:
        with urllib.request.urlopen(f"{base_url}{href}") as res:
            assert res.status == 200, href
    tags = page.eval_on_selector_all("#activities .tile .tag", "els => els.map(e => e.textContent)")
    assert tags == ["Lesson", "Lesson", "Resource", "Resource", "Resource"]


@pytest.mark.parametrize("size", [(1280, 720), (1920, 1080)])
def test_all_activity_tiles_fit_the_projector(page, base_url, size):
    page.set_viewport_size({"width": size[0], "height": size[1]})
    page.goto(f"{base_url}/#activities")
    page.wait_for_selector("#activities.active.show")
    for tile in page.locator("#activities .tile").all():
        box = tile.bounding_box()
        assert box["y"] + box["height"] <= size[1] - 30  # above the footer
    assert page.evaluate("(e => e.scrollHeight <= e.clientHeight)(document.getElementById('activities'))")


@pytest.mark.parametrize("path", LESSONS + RESOURCES)
def test_new_page_loads_cleanly_with_a_way_back(page, context, base_url, path):
    page.goto(f"{base_url}{path}")
    page.wait_for_timeout(500)
    back = page.locator("a:has-text('Activities Hub')")
    assert back.count() == 1
    assert back.get_attribute("href") == "../#activities"
    assert context.console_errors == []
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")


@pytest.mark.parametrize("path", LESSONS)
def test_lessons_keep_their_look_and_fit_under_the_hub_bar(page, base_url, path):
    page.goto(f"{base_url}{path}")
    bar = page.locator("nav.hub-nav")
    assert bar.is_visible()
    assert page.locator("link[href$='assets/hub.css']").count() == 0  # their own look, not the game show
    assert page.evaluate("document.documentElement.scrollHeight <= innerHeight")  # nothing pushed off the bottom


def test_lessons_still_move_with_the_arrow_keys(page, base_url):
    page.goto(f"{base_url}/color-psychology/")
    page.keyboard.press("ArrowRight")
    page.wait_for_function("document.querySelector('.slide.active').dataset.i === '1'")
    page.goto(f"{base_url}/blockchain-lesson/")
    before = page.inner_text("body")
    page.keyboard.press("ArrowRight")
    page.wait_for_timeout(400)
    assert page.inner_text("body") != before


def test_wireframing_examples_and_checklist(page, base_url):
    page.goto(f"{base_url}/wireframing/")
    pdfs = page.eval_on_selector_all("a[href$='.pdf']", "els => [...new Set(els.map(e => e.getAttribute('href')))]")
    assert len(pdfs) == 3
    for href in pdfs + ["completed-wireframe-example.zip", "completed-example/"]:
        with urllib.request.urlopen(f"{base_url}/wireframing/{href}") as res:
            assert res.status == 200, href
    assert page.locator(".rp-shot").count() == 3
    boxes = page.locator("#wf-checks input")
    for i in range(boxes.count()):
        boxes.nth(i).check()
    assert page.inner_text("#wf-count") == "7 of 7 done"
    assert page.locator("#wf-done").is_visible()
    page.reload()
    assert page.inner_text("#wf-count") == "7 of 7 done"  # remembered on this device


def test_zoom_background_maker_downloads_a_1080p_png(page, base_url, tmp_path):
    page.goto(f"{base_url}/zoom-backgrounds/")
    with urllib.request.urlopen(f"{base_url}/zoom-backgrounds/brb-please-stand-by.jpg") as res:
        assert res.status == 200
    page.click("[data-style='code']")
    page.fill("input[name=title]", "Brb, coffee")
    with page.expect_download() as info:
        page.click("#zb-download")
    path = tmp_path / "bg.png"
    info.value.save_as(path)
    data = path.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    width, height = int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
    assert (width, height) == (1920, 1080)
    assert info.value.suggested_filename == "zoom-background-code.png"


def test_bootstrap_templates_gallery_and_starter(page, base_url):
    page.goto(f"{base_url}/bootstrap-templates/")
    cards = page.locator("#bt-gallery .bt-card")
    assert cards.count() == 33
    page.click(".bt-filters [data-filter='navbar']")
    assert page.locator("#bt-gallery .bt-card:visible").count() == 6
    hrefs = page.eval_on_selector_all("#bt-gallery a", "els => els.map(e => e.href)")
    assert all(re.fullmatch(r"https://getbootstrap\.com/docs/5\.3/examples/[a-z-]+/", h) for h in hrefs)
    # the starter page uses the same Bootstrap and fingerprints as the hub itself
    starter = page.inner_text("#bt-starter")
    page.goto(f"{base_url}/")
    for sel in ["link[href*='bootstrap@5.3.9']", "script[src*='bootstrap@5.3.9']"]:
        assert page.get_attribute(sel, "integrity") in starter
