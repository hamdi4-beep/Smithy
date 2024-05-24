import colorsys
import itertools
import random
import string
from collections import defaultdict

from lib.aery.brainiac.braincell import Braincell
from lib.tools.file_tools.files import make_path_exist, relative_project_temp_path, quickwrite


class Friendster:
    bigrams = [''.join(bigram) for bigram in itertools.product(string.ascii_letters, repeat=2)]
    # bigrams = [
    #     "th", "he", "in", "er", "an", "re", "on", "at", "en", "nd",
    #     "ti", "es", "or", "te", "of", "ed", "is", "it", "al", "ar",
    #     "st", "to", "nt", "ng", "se", "ha", "as", "ou", "io", "le",
    #     "ve", "co", "me", "de", "hi", "ri", "ro", "ic", "ne", "ea",
    #     "ra", "ce", "li", "ch", "ll", "be", "ma", "si", "om", "ur",
    #     "ca", "el", "ta", "la", "ns", "di", "fo", "ho", "pe", "ec",
    #     "pr", "no", "ct", "us", "ac", "ot", "il", "tr", "ly", "nc",
    #     "et", "ut", "ss", "so", "rs", "un", "lo", "wa", "ge", "ie",
    #     "wh", "ee", "wi", "em", "ad", "ol", "rt", "po", "we", "na",
    #     "ul", "ni", "ts", "mo", "ow", "pa", "im", "mi", "ai", "sh",
    #     "ir", "su", "id", "os", "iv", "ia", "am", "fi", "ci", "vi",
    #     "pl", "ig", "tu", "ev", "ld", "ry", "mp", "fe", "bl", "ab",
    #     "gh", "ty", "op", "wo", "sa", "ay", "ex", "ke", "fr", "oo",
    #     "bu", "up", "bi", "qu", "ax", "ej", "fu", "ep", "oj", "fa",
    #     "ko", "if", "ju", "ka", "ky", "ja", "nu", "pu", "py", "qi",
    #     "xi", "xo", "ye", "yi", "yu", "za", "zi", "zo", "ae", "ai",
    #     "ao", "au", "aw", "ay", "ea", "ei", "eo", "eu", "ew", "ey",
    #     "ia", "ie", "iu", "oa", "oe", "oi", "oo", "ou", "ow", "oy",
    #     "ua", "ue", "ui", "uo", "uu", "uw", "uy", "ya", "ye", "yi",
    #     "yo", "yu", "yw", "za", "ze", "zi", "zo", "zu", "zw", "zy",
    #     "zz", "aa", "bb", "cc", "dd", "ff", "gg", "hh", "jj", "kk",
    #     "ll", "mm", "nn", "pp", "qq", "rr", "ss", "tt", "vv", "ww",
    #     "xx", "bc", "bd", "bf", "bg", "bh", "bj", "bk", "bl", "bm"
    # ]
    # common_words = ['help me', 'i am broken', 'get help']
    common_words = [
        # Social Function Words
        "more", "please", "thank you", "hi", "hello", "bye-bye", "again", "sorry", "uh-oh",
        "yes", "uh-huh", "okay", "no", "uh-uh",

        # Common Action Words (Verbs)
        "eat", "drink", "go", "stop", "run", "jump", "walk", "sleep", "night-night", "wash", "kiss",
        "open", "close", "push", "pull", "fix", "broke", "play", "want", "hug", "love", "hurt",
        "tickle", "give", "gimme", "all gone", "all done", "dance", "help", "fall", "shake", "see",
        "watch", "look", "sit", "stand", "throw", "catch", "blow", "cry", "throw", "swing", "slide",
        "climb", "ride", "rock", "come", "c'mon", "color", "draw",

        # Location Words (Prepositions)
        "up", "down", "in", "out", "off", "on", "here", "there", "around", "under", "behind", "over",

        # Descriptive Words (Adjectives/Adverbs)
        "big", "little", "hot", "cold", "loud", "quiet", "yucky", "icky", "scary", "funny", "silly",
        "dirty", "clean", "gentle", "wet", "soft", "fast", "slow", "red", "blue", "yellow", "green",
        "pink", "orange", "purple", "black", "white", "brown", "all", "none", "more", "some", "rest",
        "1", "2", "3",

        # Early Pronouns
        "me", "mine", "my", "I", "you", "it", "he", "she", "him", "her",

        # Common Nouns
        "ball", "book", "choo-choo", "train", "bike", "rain", "bubbles", "car", "truck", "boat",
        "plane", "baby", "bowl", "spoon", "diaper", "sock", "shoe", "shirt", "pants", "hat", "star",
        "flower", "house", "tree", "brush", "towel", "bath", "chair", "table", "bed", "blanket", "light",
        "cookie", "cracker", "chip", "cheese", "apple", "banana", "ice cream", "cereal", "cheerios", "O's",
        "candy", "milk", "juice", "water", "dog", "cat", "fish", "bird", "duck", "cow", "horse", "bunny",
        "bear", "pig", "lion", "elephant", "giraffe", "zebra", "monkey", "chicken", "butterfly", "bee",
        "frog", "alligator", "snake",

        # Names and Characters
        "Mama", "Dada", "Elmo", "Dora", "Diego"
    ]

    def __init__(self, brain: Braincell, extroversion=0):
        self.name = brain.name
        self.brain = brain
        self.extroversion = extroversion
        self.color = self.calculate_color()
        self.last_said = []
        self.last_heard = []
        self.memory = {}
        random.shuffle(self.bigrams)
        self.word_map = defaultdict(lambda: self.common_words.pop(0))

    def __repr__(self):
        return f"Friendster(name={self.name}, brain={self.brain})"

    def calculate_color(self):
        # Normalize extroversion from -1 to 1 to a hue value from 0 (red) to 0.83 (purple)
        hue = (self.extroversion + 1) / 2 * 0.83  # Scale and offset to map -1 to 1 into 0 to 0.83
        return colorsys.hsv_to_rgb(hue, 1, 1)  # Full saturation and brightness for vivid colors

    def _encode_memories(self):
        while len(self.last_said) > 0:
            last_said_words = self.last_said.pop()
            self.listen(f'Do you want to remember this: \n {last_said_words}')
            answer = self.brain.choice(['Y', 'N'])
            if answer == 'Y':
                self.encode_memory(last_said_words)
        while len(self.last_heard) > 0:
            last_heard_words = self.last_heard.pop()
            self.listen(f'IGNORE: Do you want to remember this: \n {last_heard_words}')
            answer = self.brain.choice(['Y', 'N'])
            if answer == 'Y':
                self.encode_memory(last_heard_words)

    def encode_memory(self, value):
        self.memory[self.brain.randint(0, 1000)] = value

    def remember(self, key):
        self.listen(f'I am looking for any information you have regarding: {key}')
        for memory_key, memory_value in self.memory.items():
            self.listen(f'{memory_key}:{memory_value}')

    def talk(self, max_words=18):
        built_string = []
        ready_to_send = False
        result_string = ""
        for i in range(self.brain.randint(3, max_words)):
            built_string.append(self.brain.choice(self.common_words))
            result_string = ' '.join(built_string)
            # self.listen(f'{i}:{result_string}')

        self.last_said.append(result_string)
        return result_string

    def learn_word(self, word):
        self.common_words.append(word)

    def listen(self, message):
        if not message.startswith("IGNORE"):
            self.last_heard.append(message)
        for word in message.split(' '):
            self.learn_word(word.strip())
        self.brain.read_text(message)

    def save(self):
        self._encode_memories()
        # if self.brain.so_random() > 0.9:
        #     random.shuffle(self.common_words)
        print(len(self.common_words))
        brains_directory_path = make_path_exist(relative_project_temp_path(), 'brains')
        friendsters_directory_path = make_path_exist(relative_project_temp_path(), 'friendsters')
        quickwrite(self.brain, f'{self.name}.pkl', directory_path=brains_directory_path)
        quickwrite(self, f'{self.name}.pkl', directory_path=friendsters_directory_path)
