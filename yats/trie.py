from typing import Dict

class Trie:
    """A simple implementation of a Trie (prefix tree) data structure."""
    class TrieNode:
        """A node in the Trie."""
        def __init__(self):
            """Initialize the TrieNode with an empty dictionary of children and a flag for end of word."""
            self.children: Dict[str, 'Trie.TrieNode'] = {}
            self.is_end_of_word: bool = False

    def __init__(self):
        """Initialize the Trie with a root node."""
        self.root: 'Trie.TrieNode' = self.TrieNode()

    def clear(self):
        """Clear the Trie by reinitializing the root node."""
        self.root = self.TrieNode()

    def insert(self, word: str):
        """Insert a word into the Trie."""
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = self.TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word: str) -> bool:
        """Search for a word in the Trie. Returns True if the word exists, False otherwise."""
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word
    

if __name__ == "__main__":
    trie = Trie()
    trie.insert("hello")
    trie.insert("world")
    print(trie.search("hello"))  # True
    print(trie.search("world"))  # True
    print(trie.search("hi"))     # False
    trie.clear()
    print(trie.search("hello"))  # False