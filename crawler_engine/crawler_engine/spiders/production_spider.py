import scrapy
import trafilatura
from urllib.parse import urlparse
from scrapy_playwright.page import PageMethod


class ProductionSpider(scrapy.Spider):
    name = "production"

    def __init__(self, start_url=None, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if not start_url:
            raise ValueError("Provide start_url argument")

        self.start_urls = [start_url]
        parsed = urlparse(start_url)
        self.allowed_domains = [parsed.netloc]

    def start_requests(self):
        for url in self.start_urls:
            yield scrapy.Request(
                url,
                meta={
                    "playwright": True,
                    "playwright_page_methods": [
                        PageMethod("wait_for_load_state", "networkidle")
                    ],
                },
                callback=self.parse
            )

    def parse(self, response):

        # Clean article text
        clean_text = trafilatura.extract(response.text)

        yield {
            "url": response.url,
            "title": response.css("title::text").get(),
            "content": clean_text
        }

        # Discover hyperlinks
        for href in response.css("a::attr(href)").getall():
            yield response.follow(
                href,
                callback=self.parse,
                meta={
                    "playwright": True,
                    "playwright_page_methods": [
                        PageMethod("wait_for_load_state", "networkidle")
                    ],
                }
            )