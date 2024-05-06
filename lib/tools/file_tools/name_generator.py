import datetime
import random
import string
import uuid

from lib.tools.standard import *


class FilenameGenerator:
    def __init__(self, base_phrase=None, delimiter='-', replace_spaces=True, word_choice="all"):
        if base_phrase is None:
            base_phrase = ""
        if replace_spaces:
            self.base_phrase = base_phrase.replace(' ', '')
        else:
            self.base_phrase = base_phrase
        self.delimiter = delimiter
        self.word_choice = word_choice

    @property
    def word(self):
        word_mapping = {
            "all": self.base_phrase,
            'first': self.first_word(),
            'last': self.last_word(),
            'random': chaos_helper.choice(self.base_phrase.split())
        }
        return word_mapping[self.word_choice]

    def first_word(self):
        word = self.base_phrase.split()[0]
        return word

    def last_word(self):
        word = self.base_phrase.split()[-1]
        return word

    def middle_word(self):
        words = self.base_phrase.split()
        word = words[len(words) // 2] if len(words) > 1 else words[0]
        return word

    def word_with_date(self):
        date = datetime.date.today().strftime("%Y-%m-%d")  # format date as YYYYMMDD
        return f"{self.word}{self.delimiter}{date}"

    def word_with_datetime(self):
        date_time = datetime.datetime.now().strftime(not_isoformat)  # format datetime as YYYYMMDDHHMMSS
        return f"{self.word}{self.delimiter}{date_time}"

    def word_with_uuid(self, n=4):
        # get n-characters of a UUID
        uid = str(uuid.uuid4())[:n]
        return f"{self.word}{self.delimiter}{uid}"

    def word_with_random_chars(self, n=4):
        # get n random characters
        chars = ''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(n))
        return f"{self.word}{self.delimiter}{chars}"
