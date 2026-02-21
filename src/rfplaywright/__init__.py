from dataclasses import dataclass
from typing import assert_never
from uuid import UUID, uuid4

from playwright.sync_api import Browser, BrowserContext, sync_playwright
from robot.libraries.BuiltIn import BuiltIn
from robotlibcore import HybridCore

from .types import Browsers
from .utils import robot_keyword


@dataclass
class BrowserInfo:
    browser: Browser
    id: UUID = uuid4()


@robot_keyword(["Browser Control"])
class rfplaywright(HybridCore):
    ROBOT_LIBRARY_SCOPE = "GLOBAL"
    # ROBOT_LIBRARY_CONVERTERS = {}

    __current_browser = None
    __current_context = None
    __current_page = None

    def __init__(self):
        libraries = []
        self.playwright = None
        self.browsers = []

        if BuiltIn().robot_running:
            self.playwright = sync_playwright().start()

        super().__init__(libraries)

    def new_browser(self, browser_type: Browsers, **kwargs) -> Browser:
        if self.playwright:
            match browser_type:
                case Browsers.CHROMIUM:
                    browser = self.playwright.chromium.launch(**kwargs)
                case Browsers.FIREFOX:
                    browser = self.playwright.firefox.launch(**kwargs)
                case Browsers.WEBKIT:
                    browser = self.playwright.webkit.launch(**kwargs)
                case _:
                    assert_never(Browsers)
        else:
            raise RuntimeError("Playwright not started")

        self.__current_browser = BrowserInfo(browser)

        return browser

    def new_context(self, browser: Browser, **kwargs):
        ctx = browser.new_context(**kwargs)
        self.__current_context = ctx
        return ctx

    def new_page(self, context: BrowserContext, url: str | None = None):
        page = context.new_page()
        if url:
            page.goto(url)

        self.__current_page = page

        return page

    def close(self):
        pass
