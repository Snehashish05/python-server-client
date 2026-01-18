from re import sub, search

pattern = '[^a-zA-Z0-9 ]'

class Poem:

    def __init__(self):
        self.lines = []
        fobj = open("poem.txt", "r")
        for line in fobj:
            self.lines.append(line)

    # RegEx and Enumerate()
    def cleanByEnumerate(self):
        lines = []
        for index, line in enumerate(self.lines):
            
            line = line.strip()
            line = sub(pattern, '', line)
            lines.append(line)
        self.lines = lines
        #return self.lines

    def cleanByMap(self):
        self.lines = list(map(lambda line: sub(pattern, '', line), self.lines))
        #return self.lines
        

    def cleanByComprehension(self):
        self.lines = [sub(pattern, '', line) for line in self.lines]
        #return self.lines

    def getLines(self, word):
        result = [word]
        for line in range(len(self.lines)):
            tokens = self.lines[line].split()
            if word in tokens:
                result.append((line+1, self.lines[line]))
        return result
