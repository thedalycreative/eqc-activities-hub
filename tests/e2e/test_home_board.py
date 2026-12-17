from conftest import rows, seed, unlock

EMOJI = {
    "emoji-1": {"contributor": "Sam", "category": "Movie", "answer": "The Lion King",
                "clue": "🦁👑", "submittedAt": 1000, "revealed": False},
}
TRUTHS = {
    "truths-1": {"name": "Jo", "lieSource": "ai", "submittedAt": 2000, "revealed": False,
                 "items": [{"text": "I can juggle", "isLie": False},
                           {"text": "I once lived in Darwin", "isLie": True},
                           {"text": "I have a dog", "isLie": False}]},
}


def open_home(page, base_url):
    page.goto(f"{base_url}/")
    seed(page, "emoji", EMOJI)
    seed(page, "truths", TRUTHS)
    page.wait_for_function("document.querySelectorAll('#noticeboard .nb-card').length === 2")


def tap_pin(page):
    for d in "2468":
        page.locator(f".pin-pad [data-digit='{d}']").click()


def test_board_shows_seeded_cards(page, base_url):
    open_home(page, base_url)
    cards = page.locator("#noticeboard .nb-card")
    assert cards.count() == 2
    emoji = page.locator(".nb-card[data-kind='emoji']")
    assert "🦁👑" in emoji.inner_text()
    assert "The Lion King" not in page.inner_text("#noticeboard")
    assert "Darwin" in page.locator(".nb-card[data-kind='truths']").inner_text()


def test_newest_card_first(page, base_url):
    open_home(page, base_url)
    assert page.locator("#noticeboard .nb-card").first.get_attribute("data-kind") == "truths"


def test_filter_chips(page, base_url):
    open_home(page, base_url)
    page.click(".nb-filter[data-filter='emoji']")
    assert page.locator("#noticeboard .nb-card:visible").count() == 1
    page.click(".nb-filter[data-filter='truths']")
    assert page.locator("#noticeboard .nb-card:visible").get_attribute("data-kind") == "truths"
    page.click(".nb-filter[data-filter='all']")
    assert page.locator("#noticeboard .nb-card:visible").count() == 2


def test_reveal_needs_pin_then_flips(page, base_url):
    open_home(page, base_url)
    page.click(".nb-card[data-kind='emoji']")
    page.click(".spotlight .reveal-btn")
    assert page.locator(".pin-pad").is_visible()
    tap_pin(page)
    page.wait_for_selector(".spotlight .nb-answer:has-text('The Lion King')")
    page.wait_for_function("JSON.parse(localStorage.getItem('fake-db')).rows.emoji['emoji-1'].revealed === true")
    page.keyboard.press("Escape")
    # The card on the board stays revealed too.
    assert "The Lion King" in page.locator(".nb-card[data-kind='emoji']").inner_text()

    page.click(".nb-card[data-kind='truths']")
    page.click(".spotlight .reveal-btn")
    page.wait_for_selector(".spotlight .stamp.lie")
    stamps = page.locator(".spotlight .stamp")
    assert sorted(stamps.all_inner_texts()) == ["LIE!", "TRUE", "TRUE"]
    lie_item = page.locator(".spotlight .nb-item:has(.stamp.lie)")
    assert "Darwin" in lie_item.inner_text()


def test_clear_board(page, context, base_url):
    unlock(context)
    open_home(page, base_url)
    page.click("#nb-clear")
    page.click(".confirm-yes")
    page.wait_for_selector("#noticeboard .nb-empty")
    assert rows(page, "emoji") == {}
    assert rows(page, "truths") == {}


def test_delete_card(page, context, base_url):
    unlock(context)
    open_home(page, base_url)
    page.locator(".nb-card[data-kind='emoji'] .nb-delete").click()
    page.wait_for_function("document.querySelectorAll('#noticeboard .nb-card').length === 1")
    assert rows(page, "emoji") == {}


def test_board_escapes_html(page, base_url):
    page.goto(f"{base_url}/")
    seed(page, "emoji", {"emoji-x": {"contributor": "<img src=x onerror=alert(1)>", "category": "Movie",
                                      "answer": "<b>bold</b>", "clue": "😀", "submittedAt": 5, "revealed": True}})
    page.wait_for_selector("#noticeboard .nb-card", state="attached")
    assert page.locator("#noticeboard img").count() == 0
    assert page.locator("#noticeboard b").count() == 0
    assert "<img src=x onerror=alert(1)>" in page.inner_text("#noticeboard")


def test_new_card_appears_live(page, base_url):
    open_home(page, base_url)
    seed(page, "emoji", {"emoji-2": {"contributor": "Ali", "category": "Song", "answer": "Shake It Off",
                                      "clue": "🫨📴", "submittedAt": 9000, "revealed": False}})
    page.wait_for_function("document.querySelectorAll('#noticeboard .nb-card').length === 3", timeout=2000)
    assert "🫨📴" in page.locator("#noticeboard .nb-card").first.inner_text()


def test_join_qr_modal(page, base_url):
    page.goto(f"{base_url}/")
    page.click("#join-strip [data-qr='emoji']")
    modal = page.locator(".modal")
    assert modal.locator("svg").count() >= 1
    assert "localhost:8765/class-games/emoji.html" in modal.inner_text()
    assert "Clues pop up on the noticeboard" in modal.inner_text()


def test_home_has_no_console_errors(page, context, base_url):
    open_home(page, base_url)
    assert context.console_errors == []


# ── 📝 Post a note ──────────────────────────────────────────────

PNG = ("data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8"
       "z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==")
NOTES = {
    "note-1": {"kind": "text", "text": "Hi everyone!", "contributor": "Priya", "submittedAt": 3000},
    "note-2": {"kind": "drawing", "drawing": PNG, "contributor": "", "submittedAt": 4000},
}


def test_notes_and_drawings_show_on_the_board(page, base_url):
    open_home(page, base_url)
    seed(page, "note", NOTES)
    page.wait_for_function("document.querySelectorAll('#noticeboard .nb-card').length === 4")
    drawing = page.locator(".nb-card[data-kind='note'][data-id='note-2']")
    assert drawing.locator("img.nb-drawing").get_attribute("src") == PNG
    assert "from someone" in drawing.inner_text()
    note = page.locator(".nb-card[data-kind='note'][data-id='note-1']")
    assert "Hi everyone!" in note.inner_text() and "from Priya" in note.inner_text()
    page.click(".nb-filter[data-filter='note']")
    assert page.locator(".nb-card:visible").count() == 2
    note.click()  # spotlight, with nothing to reveal
    assert "Hi everyone!" in page.inner_text(".modal")
    assert page.locator(".modal .reveal-btn").count() == 0


def test_board_refuses_unsafe_drawings(page, base_url):
    open_home(page, base_url)
    seed(page, "note", {
        "note-x": {"kind": "drawing", "drawing": "javascript:alert(1)", "submittedAt": 1},
        "note-y": {"kind": "drawing", "drawing": "data:image/svg+xml;base64,PHN2Zz48L3N2Zz4=", "submittedAt": 2},
        "note-z": {"kind": "text", "text": "<img src=x onerror=alert(1)>", "submittedAt": 3},
    })
    page.wait_for_function("document.querySelectorAll('#noticeboard .nb-card').length === 3")
    assert page.locator("#noticeboard img").count() == 0
    assert "<img src=x onerror=alert(1)>" in page.inner_text("#noticeboard .nb-card[data-kind='note']")


def test_clear_board_removes_notes_too(page, context, base_url):
    unlock(context)
    open_home(page, base_url)
    seed(page, "note", NOTES)
    page.wait_for_function("document.querySelectorAll('#noticeboard .nb-card').length === 4")
    page.click("#nb-clear")
    page.click(".confirm-yes")
    page.wait_for_function("document.querySelectorAll('#noticeboard .nb-card').length === 0")
    assert rows(page, "note") == {}


def test_phone_posts_a_written_note(context, base_url):
    board = context.new_page()
    open_home(board, base_url)
    phone = context.new_page()
    phone.set_viewport_size({"width": 390, "height": 844})
    phone.goto(f"{base_url}/class-games/note.html")
    phone.click("#submit")
    assert "Write something first" in phone.inner_text("#error")
    phone.fill("textarea[name=text]", "  See you Monday  ")
    assert phone.inner_text("#note-count") == "18/140"
    phone.click("#submit")
    phone.wait_for_selector("#done:not([hidden])")
    assert "See you Monday" in phone.inner_text("#done-preview")
    board.wait_for_selector(".nb-card[data-kind='note']:has-text('See you Monday')")
    assert "from someone" in board.inner_text(".nb-card[data-kind='note']")
    saved = list(rows(phone, "note").values())[0]
    assert saved["kind"] == "text" and saved["text"] == "See you Monday" and saved["contributor"] == ""


def test_phone_posts_a_drawing_with_undo(context, base_url):
    board = context.new_page()
    open_home(board, base_url)
    phone = context.new_page()
    phone.set_viewport_size({"width": 390, "height": 844})
    phone.goto(f"{base_url}/class-games/note.html")
    phone.click("#mode-draw")
    phone.click("#submit")
    assert "Draw something first" in phone.inner_text("#error")
    pad = phone.locator("#pad").bounding_box()

    def stroke(y):
        phone.mouse.move(pad["x"] + 40, pad["y"] + y)
        phone.mouse.down()
        for i in range(12):
            phone.mouse.move(pad["x"] + 40 + i * 20, pad["y"] + y + i * 4)
        phone.mouse.up()

    def pixel(y):
        """The colour on the pad where a stroke at height y starts."""
        return phone.evaluate("""([x, y]) => {
            const pad = document.getElementById('pad');
            const r = pad.getBoundingClientRect();
            const d = pad.getContext('2d').getImageData(Math.round(x * pad.width / r.width), Math.round(y * pad.height / r.height), 1, 1).data;
            return [d[0], d[1], d[2]];
        }""", [40, y])

    phone.click("[aria-label='Red pen']")
    stroke(40)
    stroke(140)
    assert pixel(40) == [255, 90, 78] and pixel(140) == [255, 90, 78]
    phone.click("#undo")  # drops only the last stroke
    assert pixel(40) == [255, 90, 78]
    assert pixel(140) == [255, 255, 255]
    phone.fill("input[name=name]", "Ali")
    phone.click("#submit")
    phone.wait_for_selector("#done:not([hidden]) img")
    card = board.locator(".nb-card[data-kind='note']")
    card.wait_for()
    assert card.locator("img.nb-drawing").get_attribute("src").startswith("data:image/")
    assert "from Ali" in card.inner_text()
