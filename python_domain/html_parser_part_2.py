# HackerRank: HTML Parser - Part 2
from html.parser import HTMLParser
class MyHTMLParser(HTMLParser):
    def handle_comment(self, data):
        lines = len(data.split(chr(10)))
        if lines > 1:
            print('>>> Multi-line Comment')
        else:
            print('>>> Single-line Comment')
        if data.strip():
            print(data)
    def handle_data(self, data):
        if data != chr(10):
            print('>>> Data')
            print(data)
n = int(input())
html_code = ''
for i in range(n):
    html_code += input() + chr(10)
parser = MyHTMLParser()
parser.feed(html_code)
parser.close()
