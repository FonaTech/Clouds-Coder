"""Exercise the Web workspace's HTML preview under repeated state refreshes."""

import os
from pathlib import Path
import unittest

import Clouds_Coder as cc

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None


@unittest.skipUnless(sync_playwright, "Playwright is unavailable")
class WebHtmlPreviewTests(unittest.TestCase):
    def test_unchanged_snapshot_keeps_the_live_html_frame(self):
        marker = "async function _renderHtmlPreviewTab"
        script = marker + cc.APP_JS.split(marker, 1)[1].split("function renderActivePreview(", 1)[0]
        with sync_playwright() as playwright:
            executable = os.getenv("EVOLUTION_BROWSER_EXECUTABLE")
            mac_chrome = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
            if not executable and mac_chrome.is_file():
                executable = str(mac_chrome)
            if not executable and not Path(playwright.chromium.executable_path).is_file():
                self.skipTest("Chromium is unavailable")
            browser = playwright.chromium.launch(executable_path=executable)
            try:
                page = browser.new_page()
                page.route("https://preview.test/**", lambda route: route.fulfill(
                    content_type="text/html", body="<main id='scene'>WebGL preview fixture</main>"))
                page.set_content("<div id='previewBody'></div>")
                page.add_script_tag(content="""
                    const S={activeId:'s1',previewNonce:0};
                    const tab={id:'p:scene.html',path:'scene.html',codeStageId:'latest'};
                    const body=document.querySelector('#previewBody');
                    let revision='stage-a', stageRequests=0, fail=false;
                    const activePreviewTab=()=>tab;
                    const api=async()=>{
                        stageRequests++;
                        if(fail)throw Error('temporary failure');
                        return {latest_id:revision,stages:[{id:revision}]};
                    };
                    const previewCodeStagesUrl=()=>'/stages';
                    const previewFileUrl=(id,path)=>`https://preview.test/${id}/${path}?revision=${revision}`;
                    const _previewRenderStageSelector=()=>{};
                    const _previewResetStageUi=()=>{};
                    const esc=String;
                """ + script)
                page.evaluate("_renderHtmlPreviewTab(tab,body)")
                page.frame_locator("iframe").locator("#scene").wait_for()
                page.evaluate("window.firstFrame=body.querySelector('iframe')")
                page.evaluate("_renderHtmlPreviewTab(tab,body)")
                self.assertTrue(page.evaluate("body.querySelector('iframe')===window.firstFrame"))
                page.evaluate("Promise.all([_renderHtmlPreviewTab(tab,body),_renderHtmlPreviewTab(tab,body)])")
                self.assertEqual(page.evaluate("stageRequests"), 3)
                page.evaluate("fail=true; _renderHtmlPreviewTab(tab,body)")
                self.assertTrue(page.evaluate("body.querySelector('iframe')===window.firstFrame"))
                page.evaluate("fail=false")
                page.evaluate("revision='stage-b'; _renderHtmlPreviewTab(tab,body)")
                page.frame_locator("iframe").locator("#scene").wait_for()
                self.assertIn("stage-b", page.locator("iframe").get_attribute("src"))
                self.assertFalse(page.evaluate("body.querySelector('iframe')===window.firstFrame"))
            finally:
                browser.close()
