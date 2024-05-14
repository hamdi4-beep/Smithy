import colorsys

from lib.tools.file_tools.files import make_path_exist, relative_project_temp_path, quickwrite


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

    def __init__(self, brain, extroversion):
        self.name = brain.name
        self.brain = brain
        self.extroversion = extroversion
        self.color = self.calculate_color()

    def __repr__(self):
        return f"Friendster(name={self.name}, brain={self.brain})"

    def calculate_color(self):
        # Normalize extroversion from -1 to 1 to a hue value from 0 (red) to 0.83 (purple)
        hue = (self.extroversion + 1) / 2 * 0.83  # Scale and offset to map -1 to 1 into 0 to 0.83
        return colorsys.hsv_to_rgb(hue, 1, 1)  # Full saturation and brightness for vivid colors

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

    def listen(self, message):
        self.brain.read_text(message)

    def save(self):
        directory_path = make_path_exist(relative_project_temp_path(), 'brains')
        quickwrite(self.brain, f'{self.name}.pkl', directory_path=directory_path)
