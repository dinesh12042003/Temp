import scrapy
import trafilatura
from scrapy_playwright.page import PageMethod


class UniversalSpider(scrapy.Spider):
    name = "universal"
    start_urls = ["http://localhost:8000"]

    def parse(self, response):
        # Extract clean text
        downloaded = response.text
        clean_text = trafilatura.extract(downloaded)

        yield {
            "url": response.url,
            "title": response.css("title::text").get(),
            "content": clean_text
        }

        # Follow all hyperlinks
        for link in response.css("a::attr(href)").getall():
            yield response.follow(
                link,
                callback=self.parse,
                meta={
                    "playwright": True,
                    "playwright_page_methods": [
                        PageMethod("wait_for_timeout", 1000)
                    ],
                }
            )