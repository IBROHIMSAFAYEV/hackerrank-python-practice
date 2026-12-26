# HackerRank: Detect HTML Tags, Attributes and Attribute Values

from html.parser import HTMLParser
class MyHTMLParser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print(tag)
        for name, value in attrs:
            print('-> {} > {}'.format(name, value))
n = int(input())
html_code = ''
for i in range(n):
    html_code += input() + chr(10)
parser = MyHTMLParser()
parser.feed(html_code)
parser.close()
