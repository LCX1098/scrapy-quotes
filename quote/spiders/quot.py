import scrapy
from quote.items import QuoteItem
 
class QuotSpider(scrapy.Spider):
    name = "quot"
    #allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com"]

    def parse(self, response):
        for item in response.xpath('//div[@class="quote"]'):
            quot= QuoteItem()
            quot["text"]=item.xpath('.//span[@class="text"]/text()').get()
            quot["author"]=item.xpath('.//small[@class="author"]/text()').get()
            quot["tag"]=item.xpath('.//a[@class="tag"]/text()').get()
            
            yield quot
        
        
        next_page=response.xpath('//nav/ul[@class="pager"]/li[@class="next"]/a/@href').get()     
        if next_page:
            yield   response.follow(next_page,callback=self.parse)
            
        