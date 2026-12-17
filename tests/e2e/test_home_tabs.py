"""The home page as a projector screen: Bootstrap tabs, no page scrolling, light and dark."""
import pytest
from conftest import show_tab

TABS = ["games", "noticeboard", "picker", "activities", "clones"]


def open_home(page, base_url, hash=""):
    page.goto(f"{base_url}/{hash}")
    page.wait_for_selector("#picker-root .picker-wrap", state="attached")


def open_tab(page):
    return page.evaluate("document.querySelector('.hub-pane.active').id")


def test_bootstrap_loads_from_the_cdn(page, base_url):
    open_home(page, base_url)
    assert page.locator("link[href*='cdn.jsdelivr.net/npm/bootstrap@5.3.9'][integrity^='sha384-']").count() == 1
    assert page.locator("script[src*='cdn.jsdelivr.net/npm/bootstrap@5.3.9'][integrity^='sha384-']").count() == 1
    assert page.evaluate("typeof bootstrap.Tab") == "function"


def test_games_tab_is_open_first(page, base_url):
    open_home(page, base_url)
    assert open_tab(page) == "games"
    assert page.get_attribute("#tab-games", "aria-selected") == "true"
    assert not page.locator("#noticeboard").is_visible()


def test_clicking_a_tab_shows_its_panel_and_updates_the_address(page, base_url):
    open_home(page, base_url)
    show_tab(page, "activities")
    assert page.locator("#activities .tile").first.is_visible()
    assert not page.locator("#games").is_visible()
    assert page.evaluate("location.hash") == "#activities"
    show_tab(page, "games")
    assert page.evaluate("location.hash") == ""


@pytest.mark.parametrize("name", TABS)
def test_address_opens_the_tab(page, base_url, name):
    open_home(page, base_url, f"#{name}")
    page.wait_for_selector(f"#{name}.active.show")
    assert open_tab(page) == name


def test_number_keys_switch_tabs(page, base_url):
    open_home(page, base_url)
    for key, name in zip("12345", TABS):
        page.keyboard.press(key)
        page.wait_for_selector(f"#{name}.active.show")
    page.keyboard.press("3")
    page.wait_for_selector("#picker.active.show")


def test_number_keys_leave_typing_alone(page, base_url):
    open_home(page, base_url, "#picker")
    page.wait_for_selector("#picker.active.show")
    page.click("#picker-names-input")
    page.keyboard.type("Room 1")
    assert open_tab(page) == "picker"
    assert page.input_value("#picker-names-input") == "Room 1"


def test_name_picker_tile_opens_the_picker_tab(page, base_url):
    open_home(page, base_url)
    page.click("[data-game='picker']")
    page.wait_for_selector("#picker.active.show")
    assert page.locator("#picker-go").is_visible()


@pytest.mark.parametrize("size", [(1280, 720), (1920, 1080), (1366, 768)])
def test_projector_page_never_scrolls(page, base_url, size):
    page.set_viewport_size({"width": size[0], "height": size[1]})
    open_home(page, base_url)
    for name in TABS:
        show_tab(page, name)
        assert page.evaluate("document.documentElement.scrollHeight <= innerHeight"), name
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), name
    # every tab fits in one row next to the sign and the trainer buttons
    middles = page.eval_on_selector_all(".hub-bar > *", "els => els.map(e => { const r = e.getBoundingClientRect(); return r.top + r.height / 2 })")
    assert max(middles) - min(middles) < 30


def test_phone_layout_scrolls_normally(page, base_url):
    page.set_viewport_size({"width": 390, "height": 844})
    open_home(page, base_url)
    assert page.evaluate("document.documentElement.scrollHeight > innerHeight")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")


# ── Light and dark ────────────────────────────────────────────

def theme(page):
    return page.evaluate("document.documentElement.dataset.bsTheme")


@pytest.mark.parametrize("scheme", ["dark", "light"])
def test_theme_copies_the_computer_setting(page, base_url, scheme):
    page.emulate_media(color_scheme=scheme)
    open_home(page, base_url)
    assert theme(page) == scheme


def test_theme_follows_the_computer_when_nothing_is_saved(page, base_url):
    page.emulate_media(color_scheme="dark")
    open_home(page, base_url)
    page.emulate_media(color_scheme="light")
    page.wait_for_function("document.documentElement.dataset.bsTheme === 'light'")
    assert page.get_attribute(".theme-btn", "aria-label") == "Switch to dark mode"


def test_theme_button_switches_and_remembers(page, base_url):
    page.emulate_media(color_scheme="dark")
    open_home(page, base_url)
    dark_bg = page.evaluate("getComputedStyle(document.body).backgroundImage")
    page.click(".theme-btn")
    assert theme(page) == "light"
    assert page.evaluate("localStorage.getItem('eqc-theme')") == "light"
    assert page.evaluate("getComputedStyle(document.body).backgroundImage") != dark_bg
    assert page.evaluate("getComputedStyle(document.body).color") == "rgb(27, 16, 53)"
    page.reload()
    page.wait_for_selector(".theme-btn")
    assert theme(page) == "light"
    # The computer changing its setting doesn't undo a choice made with the button
    page.emulate_media(color_scheme="light")
    page.emulate_media(color_scheme="dark")
    page.wait_for_timeout(100)
    assert theme(page) == "light"
    # Switching back to match the computer forgets the choice, so it follows the computer again
    page.click(".theme-btn")
    assert theme(page) == "dark"
    assert page.evaluate("localStorage.getItem('eqc-theme')") is None


def test_saved_theme_is_set_before_the_page_paints(page, context, base_url):
    context.add_init_script("try { localStorage.setItem('eqc-theme', 'light') } catch (e) {}")
    page.emulate_media(color_scheme="dark")
    page.goto(f"{base_url}/", wait_until="commit")
    page.wait_for_selector("body")
    assert theme(page) == "light"


def test_battle_stage_stays_dark_in_light_mode(page, base_url):
    page.emulate_media(color_scheme="light")
    open_home(page, base_url)
    page.click("[data-game='battle']")
    page.wait_for_selector(".battle-stage")
    assert page.evaluate("getComputedStyle(document.querySelector('.battle-stage')).color") == "rgb(255, 248, 231)"


# ── Bootstrap and hub.css share class names: the hub's pieces still work ──

def test_hub_toast_is_visible(page, base_url):
    open_home(page, base_url)
    page.evaluate("import('/assets/hub.js').then(m => m.toast('Hello class'))")
    toast = page.locator(".toast-stack .toast")
    toast.wait_for()
    assert toast.is_visible()
    box = toast.bounding_box()
    assert box["height"] > 30
    assert page.evaluate("getComputedStyle(document.querySelector('.toast-stack .toast')).backgroundColor") == "rgb(63, 169, 245)"  # the hub's sky-blue info toast


def test_hub_pin_modal_is_visible_and_sized(page, base_url):
    open_home(page, base_url)
    page.click(".trainer-chip")
    modal = page.locator(".modal-backdrop > .modal")
    modal.wait_for()
    assert modal.is_visible()
    box = modal.bounding_box()
    assert box["width"] <= 520 and box["height"] < 700
    assert page.locator(".pin-pad [data-digit='2']").is_visible()


def test_hub_buttons_keep_their_colour_on_hover(page, base_url):
    open_home(page, base_url, "#noticeboard")
    page.wait_for_selector("#noticeboard.active.show")
    button = page.locator("#nb-clear")
    before = button.evaluate("b => getComputedStyle(b).backgroundColor")
    button.hover()
    after = button.evaluate("b => getComputedStyle(b).backgroundColor")
    border = button.evaluate("b => getComputedStyle(b).borderTopColor")
    assert before == after == "rgb(255, 90, 78)"
    assert border == "rgb(27, 16, 53)"


def test_hub_rows_do_not_stretch_buttons(page, base_url):
    open_home(page, base_url, "#picker")
    page.wait_for_selector("#picker.active.show")
    add = page.locator("#picker-add").bounding_box()
    row = page.locator("#picker-add").evaluate("b => b.parentElement.getBoundingClientRect().width")
    assert add["width"] < row / 2
