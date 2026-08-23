class TrieNode:
    def __init__(self):
        self.childrens = [None]*26
        self.isStopWord = False


class PrefixTree:

    def __init__(self):
        self.root = self.getNode()

    def getNode(self):
        return TrieNode()

    def insert(self, word: str) -> None:
        root = self.root

        for w in word:
            index = ord(w)-ord('a')
            if root.childrens[index] ==None:
                root.childrens[index] = self.getNode()
            root = root.childrens[index]

        root.isStopWord = True

    def search(self, word: str) -> bool:
        root = self.root

        for w in word:
            index = ord(w)-ord('a')
            if root.childrens[index]==None:
                return False
            root = root.childrens[index]

        return True if root.isStopWord else False

    def startsWith(self, prefix: str) -> bool:
        root = self.root

        for p in prefix:
            index = ord(p)-ord('a')
            if root.childrens[index]==None:
                return False
            root = root.childrens[index]
        return True
        
        