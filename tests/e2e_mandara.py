"""End-to-end Playwright test for Mandara coloring pad.

Run via with_server.py (handles static server):
  python3 .../with_server.py --server "python3 -m http.server 5180 --bind 127.0.0.1 --directory ." --port 5180 -- python3 tests/e2e_mandara.py
"""
import json
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

URL = os.environ.get("URL", "http://127.0.0.1:5180/")
OUT = Path(__file__).resolve().parent / "screenshots"
OUT.mkdir(exist_ok=True)

console_errors: list[str] = []
page_errors: list[str] = []
network_errors: list[str] = []
failures: list[str] = []

def fail(msg: str) -> None:
    print(f"FAIL: {msg}")
    failures.append(msg)


def ok(msg: str) -> None:
    print(f"OK:   {msg}")


def main() -> int:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(viewport={"width": 1280, "height": 900})
        page = ctx.new_page()

        page.on("console", lambda m: console_errors.append(f"{m.type}: {m.text}") if m.type in ("error", "warning") else None)
        page.on("pageerror", lambda e: page_errors.append(str(e)))
        page.on("requestfailed", lambda r: network_errors.append(f"{r.url} -> {r.failure}"))

        # 1. Load
        page.goto(URL)
        page.wait_for_load_state("networkidle")
        page.screenshot(path=str(OUT / "01-initial.png"), full_page=True)
        title = page.title()
        if "만다라" not in title:
            fail(f"title missing Korean keyword: {title!r}")
        else:
            ok(f"title: {title}")

        # 2. Check canvases exist
        for cid in ("bg", "ink", "cursor"):
            if page.locator(f"#{cid}").count() != 1:
                fail(f"missing canvas #{cid}")
            else:
                ok(f"canvas #{cid} present")

        # 3. Palette has 12 swatches
        n_sw = page.locator(".swatch").count()
        if n_sw != 12:
            fail(f"palette swatch count = {n_sw} (expected 12)")
        else:
            ok("palette: 12 swatches")

        # 4. Symmetry segmented control: 4 buttons, default 8 pressed
        seg = page.locator(".seg button")
        if seg.count() != 4:
            fail(f"symmetry buttons = {seg.count()} (expected 4)")
        else:
            pressed = page.locator('.seg button[aria-pressed="true"]').first.get_attribute("data-sym")
            if pressed != "8":
                fail(f"default symmetry = {pressed} (expected 8)")
            else:
                ok("symmetry default = 8")

        # 5. Templates: 5 options
        ntpl = page.locator(".tpl").count()
        if ntpl != 5:
            fail(f"template count = {ntpl} (expected 5)")
        else:
            ok("templates: 5")

        # 6. Draw a stroke on canvas via mouse drag
        ink = page.locator("#ink")
        box = ink.bounding_box()
        if not box:
            fail("ink canvas has no bounding box")
            browser.close()
            return finish()

        cx = box["x"] + box["width"] / 2
        cy = box["y"] + box["height"] / 2
        # draw a curve away from center
        page.mouse.move(cx + 40, cy - 60)
        page.mouse.down()
        for i in range(1, 25):
            page.mouse.move(cx + 40 + i * 4, cy - 60 + i * 3, steps=2)
        page.mouse.up()
        page.wait_for_timeout(150)
        page.screenshot(path=str(OUT / "02-after-draw.png"), full_page=True)

        # Verify stroke was recorded via JS state
        n_strokes = page.evaluate("() => window && document.querySelectorAll('#ink').length")
        # The internal state is closed over a script-scope `state`. Check pixel non-zero instead.
        pixel_painted = page.evaluate("""
          () => {
            const c = document.getElementById('ink');
            const ctx = c.getContext('2d');
            const w = c.width, h = c.height;
            const data = ctx.getImageData(0, 0, w, h).data;
            let nonZero = 0;
            for (let i = 3; i < data.length; i += 4) if (data[i] > 0) { nonZero++; if (nonZero > 50) break; }
            return nonZero;
          }
        """)
        if pixel_painted < 50:
            fail(f"drawing did not paint pixels (nonZero={pixel_painted})")
        else:
            ok(f"drawing painted pixels ({pixel_painted}+)")

        # 7. Switch symmetry to 12, redraw → still paints
        page.locator('.seg button[data-sym="12"]').click()
        sym_pressed = page.locator('.seg button[aria-pressed="true"]').get_attribute("data-sym")
        if sym_pressed != "12":
            fail(f"symmetry switch failed; pressed={sym_pressed}")
        else:
            ok("symmetry switched to 12")

        # 8. Switch color and verify aria-pressed moves
        page.locator('.swatch[data-color="#0099ff"]').click()
        pressed_color = page.locator('.swatch[aria-pressed="true"]').get_attribute("data-color")
        if pressed_color != "#0099ff":
            fail(f"color switch failed; pressed={pressed_color}")
        else:
            ok("color switched to #0099ff")

        # 9. Draw second stroke (different color & symmetry)
        page.mouse.move(cx - 80, cy + 20)
        page.mouse.down()
        for i in range(1, 30):
            page.mouse.move(cx - 80 + i * 3, cy + 20 - i * 2, steps=2)
        page.mouse.up()
        page.wait_for_timeout(150)
        page.screenshot(path=str(OUT / "03-second-stroke.png"), full_page=True)

        # 10. Undo via keyboard
        before_undo = page.evaluate("""
          () => {
            const c = document.getElementById('ink');
            const ctx = c.getContext('2d');
            const data = ctx.getImageData(0, 0, c.width, c.height).data;
            let n = 0;
            for (let i = 3; i < data.length; i += 4) if (data[i] > 0) n++;
            return n;
          }
        """)
        page.keyboard.press("u")
        page.wait_for_timeout(100)
        after_undo = page.evaluate("""
          () => {
            const c = document.getElementById('ink');
            const ctx = c.getContext('2d');
            const data = ctx.getImageData(0, 0, c.width, c.height).data;
            let n = 0;
            for (let i = 3; i < data.length; i += 4) if (data[i] > 0) n++;
            return n;
          }
        """)
        if after_undo >= before_undo:
            fail(f"undo did not reduce painted pixels (before={before_undo} after={after_undo})")
        else:
            ok(f"undo reduced pixels {before_undo} → {after_undo}")
        page.screenshot(path=str(OUT / "04-after-undo.png"), full_page=True)

        # 11. Template selection
        page.keyboard.press("2")  # rings
        page.wait_for_timeout(80)
        tpl_pressed = page.locator('.tpl[aria-pressed="true"]').get_attribute("data-tpl")
        if tpl_pressed != "rings":
            fail(f"template keyboard 2 → tpl={tpl_pressed} (expected rings)")
        else:
            ok("keyboard '2' → rings template")
        page.screenshot(path=str(OUT / "05-rings-template.png"), full_page=True)

        # 12. Save PNG via keyboard — listen for download event
        with page.expect_download(timeout=5000) as dl_info:
            page.keyboard.press("s")
        dl = dl_info.value
        suggested = dl.suggested_filename
        if not suggested.startswith("mandara-") or not suggested.endswith(".png"):
            fail(f"download filename unexpected: {suggested}")
        else:
            ok(f"PNG download triggered: {suggested}")
        save_path = OUT / "saved-output.png"
        dl.save_as(str(save_path))
        if save_path.stat().st_size < 1000:
            fail(f"saved PNG too small: {save_path.stat().st_size} bytes")
        else:
            ok(f"saved PNG size: {save_path.stat().st_size} bytes")

        # 13. Clear confirmation modal flow — open + cancel
        page.keyboard.press("c")
        page.wait_for_timeout(120)
        if not page.locator("#confirm.open").count():
            fail("clear modal did not open")
        else:
            ok("clear modal opened")
            page.locator("#confirmCancel").click()
            page.wait_for_timeout(120)
            if page.locator("#confirm.open").count():
                fail("clear modal did not close on cancel")
            else:
                ok("clear modal closed on cancel")

        # 14. Eraser tool toggles aria-pressed
        page.locator("#eraserBtn").click()
        if page.locator('#eraserBtn[aria-pressed="true"]').count() != 1:
            fail("eraser toggle failed")
        else:
            ok("eraser toggled")

        # 15. Size slider keyboard
        page.locator(".swatch").first.click()  # blur slider region; restore pen
        page.keyboard.press("]")
        page.keyboard.press("]")
        size_v = page.locator("#sizeVal").inner_text()
        if int(size_v) <= 6:
            fail(f"size keyboard ']' did not increase size; got {size_v}")
        else:
            ok(f"size after 2x ']' = {size_v}")

        # 16. Mobile viewport — layout collapses
        page.set_viewport_size({"width": 390, "height": 844})
        page.wait_for_timeout(200)
        page.screenshot(path=str(OUT / "06-mobile.png"), full_page=True)
        ok("captured mobile screenshot")

        # 17. Console/page/network errors
        if page_errors:
            for e in page_errors:
                fail(f"page error: {e}")
        else:
            ok("no page errors")

        real_console_errors = [e for e in console_errors if e.startswith("error:")]
        if real_console_errors:
            for e in real_console_errors:
                fail(f"console error: {e}")
        else:
            ok(f"no console errors (warnings: {len([e for e in console_errors if e.startswith('warning:')])})")

        if network_errors:
            # All requests should be local file:// or http://127.0.0.1
            for ne in network_errors:
                fail(f"network failure: {ne}")
        else:
            ok("no network failures")

        browser.close()
    return finish()


def finish() -> int:
    report = {
        "failures": failures,
        "page_errors": page_errors,
        "console_errors": console_errors,
        "network_errors": network_errors,
    }
    (OUT / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
    if failures:
        print(f"\nTOTAL FAILURES: {len(failures)}")
        return 1
    print("\nALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
