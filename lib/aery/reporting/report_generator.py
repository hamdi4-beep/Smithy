from lib.tools.standard import *


class ReportGenerator:
    def __init__(self, vendor, question, options, num_samples, num_brains):
        self.vendor = vendor
        self.question = question
        self.options = options
        self.num_samples = num_samples
        self.num_brains = num_brains

    def generate(self):
        stats = defaultdict(Counter)
        for brain in chaos_helper.samples(self.vendor.brains, self.num_brains):
            for _ in range(self.num_samples):
                brain.read_text(self.question)
                result = brain.choice(self.options)
                stats[brain.name][result] += 1

        new_report = {}
        for brain, count in stats.items():
            report_data = {k: v for k, v in count.items()}
            report_data['timestamp'] = datetime.datetime.now().strftime(not_isoformat)
            new_report[brain] = report_data

        return new_report
