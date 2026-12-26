# HackerRank: HTML Parser - Part 1

from html.parser import HTMLParser
class MyHTMLParser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print('Start :', tag)
        for attr in attrs:
            print('-> {} > {}'.format(attr[0], attr[1]))
    def handle_endtag(self, tag):
        print('End   :', tag)
    def handle_startendtag(self, tag, attrs):
        print('Empty :', tag)
        for attr in attrs:
            print('-> {} > {}'.format(attr[0], attr[1]))
n = int(input())
html = ''
for _ in range(n):
    html += input() + chr(10)
parser = MyHTMLParser()
parser.feed(html)
parser.close()
