from xml.sax import ContentHandler

class Handler(ContentHandler):
    def startElement(self, element, attributes):
        if element != 'Result':
            print('\nWord:\t'+element+'\n')
            print('Found in',attributes.get('total'),'line(s):\n')
        if 'line' in attributes:
            print('Line no.:',attributes.get('line'),end = '\t')

    def characters(self, textNode):
        print('Line:',textNode)
