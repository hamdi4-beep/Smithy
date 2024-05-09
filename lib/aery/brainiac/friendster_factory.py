from lib.tools.standard import *
import os
from lib.aery.brainiac.factory import BrainFactory


class Friendster:
    bigrams = [
        "th", "he", "in", "er", "an", "re", "on", "at", "en", "nd",
        "ti", "es", "or", "te", "of", "ed", "is", "it", "al", "ar",
        "st", "to", "nt", "ng", "se", "ha", "as", "ou", "io", "le",
        "ve", "co", "me", "de", "hi", "ri", "ro", "ic", "ne", "ea",
        "ra", "ce", "li", "ch", "ll", "be", "ma", "si", "om", "ur",
        "ca", "el", "ta", "la", "ns", "di", "fo", "ho", "pe", "ec",
        "pr", "no", "ct", "us", "ac", "ot", "il", "tr", "ly", "nc",
        "et", "ut", "ss", "so", "rs", "un", "lo", "wa", "ge", "ie",
        "wh", "ee", "wi", "em", "ad", "ol", "rt", "po", "we", "na",
        "ul", "ni", "ts", "mo", "ow", "pa", "im", "mi", "ai", "sh",
        "ir", "su", "id", "os", "iv", "ia", "am", "fi", "ci", "vi",
        "pl", "ig", "tu", "ev", "ld", "ry", "mp", "fe", "bl", "ab",
        "gh", "ty", "op", "wo", "sa", "ay", "ex", "ke", "fr", "oo",
        "bu", "up", "bi", "qu", "ax", "ej", "fu", "ep", "oj", "fa",
        "ko", "if", "ju", "ka", "ky", "ja", "nu", "pu", "py", "qi",
        "xi", "xo", "ye", "yi", "yu", "za", "zi", "zo", "ae", "ai",
        "ao", "au", "aw", "ay", "ea", "ei", "eo", "eu", "ew", "ey",
        "ia", "ie", "iu", "oa", "oe", "oi", "oo", "ou", "ow", "oy",
        "ua", "ue", "ui", "uo", "uu", "uw", "uy", "ya", "ye", "yi",
        "yo", "yu", "yw", "za", "ze", "zi", "zo", "zu", "zw", "zy",
        "zz", "aa", "bb", "cc", "dd", "ff", "gg", "hh", "jj", "kk",
        "ll", "mm", "nn", "pp", "qq", "rr", "ss", "tt", "vv", "ww",
        "xx", "bc", "bd", "bf", "bg", "bh", "bj", "bk", "bl", "bm"
    ]
    def __init__(self, brain):
        self.name = brain.name
        self.brain = brain

    def __repr__(self):
        return f"Friendster(name={self.name}, brain={self.brain})"

    def talk(self, max_chars=100):
        result = []
        current_length = 0
        while current_length < max_chars:
            # Decide randomly whether to add a space
            if len(result) > 0 and self.brain.so_random() < 0.15:  # 15% chance to add a space
                if current_length + 1 <= max_chars:
                    result.append(' ')
                    current_length += 1
                else:
                    break

            bigram = self.brain.choice(self.bigrams)
            if current_length + len(bigram) <= max_chars:
                result.append(bigram)
                current_length += len(bigram)
            else:
                break
        return ''.join(result)

class FriendsterFactory:
    def __init__(self, directory, brain_factory:BrainFactory):
        self.directory = directory
        self.brain_factory = brain_factory

    def __iter__(self):
        return self._generate_friendsters()

    def _generate_friendsters(self):
        for root, dirs, files in os.walk(self.directory):
            for index, file in enumerate(files):
                if file.endswith(".md"):
                    path = os.path.join(root, file)
                    with open(path, 'r', encoding='utf-8') as f:
                        text = f.read()
                    if index >= self.brain_factory.number_of_brains:
                        print(f"Out of brains. Stopping on {file}")
                        break
                    brain = self.brain_factory[index]
                    brain.read_text(text)
                    yield Friendster(brain=brain)

if __name__ == "__main__":
    change_to_project_root()
    directory = "../../Obsidian"
    print(os.listdir(directory))
    brain_factory = BrainFactory(number_of_brains=5000)
    friendster_factory = FriendsterFactory(directory, brain_factory)

    for friendster in friendster_factory:
        print(friendster)
