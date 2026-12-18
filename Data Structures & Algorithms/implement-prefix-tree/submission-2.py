class PrefixTree:

    def __init__(self, end=False):
        self.children = {}
        
        self.word_end = end

    def insert(self, word: str) -> None:
        current = self
        for letter in word:
            if letter in current.children:
                current = current.children[letter] 
            else:
                child = PrefixTree(end=False)
                current.children[letter] = child
                current = child
        current.word_end = True


    def search(self, word: str) -> bool:
        current = self
        print(word)
        for letter in word:
            if letter in current.children:
                current = current.children[letter] 
            else:
                print(letter+" not found")
                return False
        if current.word_end:
            return True
        else: 
            return False
              

    def startsWith(self, prefix: str) -> bool:
        current = self
        for letter in prefix:
            if letter in current.children:
                current = current.children[letter] 
            else:
                return False
        return True
        
        