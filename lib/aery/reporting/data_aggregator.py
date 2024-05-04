import datetime
from collections import defaultdict

from lib.tools.standard import not_isoformat


class DataAggregator:
    def __init__(self, options):
        self.options = options

    def aggregate(self, reports):
        brain_cumulative = defaultdict(lambda: defaultdict(list))
        brain_times = defaultdict(list)
        for report in reports:
            try:
                for brain, results in report.items():
                    if 'timestamp' in results:
                        results.pop('timestamp')
                    if brain_cumulative[brain]:
                        last_entry = brain_cumulative[brain]
                        for option in self.options:
                            option_total = results.get(option, 0) - last_entry[option][-1]
                            brain_cumulative[brain][option].append(option_total)
                    else:
                        for option in self.options:
                            option_total = results.get(option, 0)
                            brain_cumulative[brain][option].append(option_total)

                    timestamp = datetime.datetime.now().strftime(not_isoformat)
                    new_entry = {option: entries[-1] for option, entries in brain_cumulative[brain].items()}
                    new_entry["time"] = timestamp
                    brain_times[brain].append(new_entry)
            except Exception as e:
                print(f"Error in processing report: {e}")

        return brain_times, brain_cumulative
