import scrapy
from scrapy import Request


class BooksSpider(scrapy.Spider):
    name = "booksv3"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com/"]

    def parse(self, response, **kwargs):
        for a in response.css(".side_categories ul li ul li a"):
            yield Request(response.urljoin(a.attrib["href"]), callback=self.parse_category)

    def parse_category(self, response):
        category = self.clean_spaces(response.css(".page-header h1::text").get())
        for book in response.css("article.product_pod"):
            yield {
                "title": book.css("h3 a::attr(title)").get(),
                "image": response.urljoin(book.css(".image_container img::attr(src)").get()),
                "price": book.css(".price_color::text").get(),
                "category": category
            }

    def clean_spaces(self, string):
        if string:
            return " ".join(string.split())
