import scrapy


class BooksSpider(scrapy.Spider):
    name = "booksv2"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com/"]

    def parse(self, response, **kwargs):
        title = response.css("title::text").get()
        all_links = {
            self.clean_spaces(a.css("::text").get()): response.urljoin(a.attrib["href"])
            for a in response.css(".side_categories ul li ul li a")
        }
        yield {
            "title": self.clean_spaces(title),
            "all_links": all_links
        }

    def clean_spaces(self, string):
        if string:
            return " ".join(string.split())
