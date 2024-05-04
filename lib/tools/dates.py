import datetime


class DateFormat:
    def __init__(self, date_delimiter='-', time_delimiter=':', scheme='ymd'):
        self.date_delimiter = date_delimiter
        self.time_delimiter = time_delimiter

        self.date_formats = {
            'ymd': ['%Y', '%m', '%d'],
            'dmy': ['%d', '%m', '%Y'],
            'mdy': ['%m', '%d', '%Y']
        }

        self.time_formats = {
            'hours': '%H',
            'minutes': '%M',
            'seconds': '%S',
            'milliseconds': '%f'
        }

        self.current_format = self.date_formats.get(scheme, self.date_formats['ymd'])
        self.datetime = datetime.datetime.now()

    def get_date(self):
        return self.date_delimiter.join(self.datetime.strftime(part) for part in self.current_format)

    def get_datetime(self):
        time_format = ['%H', '%M', '%S']
        return f"{self.get_date()} {self.time_delimiter.join(self.datetime.strftime(part) for part in time_format)}"

    def get_time(self, hours=True, minutes=True, seconds=True, milliseconds=True):
        parts = []
        if hours:
            parts.append(self.time_formats['hours'])
        if minutes:
            parts.append(self.time_formats['minutes'])
        if seconds:
            parts.append(self.time_formats['seconds'])
        if milliseconds:
            parts.append(self.time_formats['milliseconds'])
        return self.time_delimiter.join(self.datetime.strftime(part) for part in parts)

    def get_raw_datetime(self):
        return self.datetime

    def time_since(self, past_datetime):
        delta = self.datetime - past_datetime
        return str(delta)

    def time_until(self, future_datetime):
        delta = future_datetime - self.datetime
        return str(delta)

    def get_weekday(self):
        return self.datetime.strftime('%A')


if __name__ == "__main__":
    df = DateFormat(scheme='dmy')
    print(df.time_since(datetime.datetime(2022, 1, 1, 1, 1, 1)))
    print(df.time_until(datetime.datetime(2024, 1, 1, 1, 1, 1)))
    print(df.get_date())
    print(df.get_weekday())
