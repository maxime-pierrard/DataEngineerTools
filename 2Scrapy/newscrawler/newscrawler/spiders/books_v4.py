import re
import scrapy
from scrapy import Request
from ..items import BookItem

RATINGS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


class BooksSpider(scrapy.Spider):
    name = "booksv4"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com/"]

    def parse(self, response, **kwargs):
        for a in response.css(".side_categories ul li ul li a"):
            yield Request(response.urljoin(a.attrib["href"]), callback=self.parse_category)

    def parse_category(self, response):
        category = self.clean_spaces(response.css(".page-header h1::text").get())
        for book in response.css("article.product_pod"):
            price = book.css(".price_color::text").get()
            stars = book.css("p.star-rating::attr(class)").get().split()
            yield BookItem(
                title=book.css("h3 a::attr(title)").get(),
                price=float(re.sub(r"[^\d.]", "", price)),
                rating=next((RATINGS[s] for s in stars if s in RATINGS), None),
                image=response.urljoin(book.css(".image_container img::attr(src)").get()),
                category=category,
                url=response.urljoin(book.css("h3 a::attr(href)").get())
            )
        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            yield Request(response.urljoin(next_page), callback=self.parse_category)

    def clean_spaces(self, string):
        if string:
            return " ".join(string.split())
