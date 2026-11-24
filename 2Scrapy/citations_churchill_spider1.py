import scrapy


class ChurchillQuotesSpider(scrapy.Spider):
    name = "citations de Churchill"
    start_urls = ["https://evene.lefigaro.fr/citations/winston-churchill"]

    def parse(self, response):
        for quote in response.xpath('//article[contains(@class, "fig-quote")]'):
            text = quote.xpath('.//p[contains(@class, "fig-quote__text")]/a/text()').get()
            author = quote.xpath('.//a[contains(@class, "fig-credit__author")]/text()').get()
            if not text or not author:
                continue
            text = " ".join(text.split()).strip("“”«» ")
            author = " ".join(author.split())
            if author == "Winston Churchill":
                yield {"text": text, "author": author}
