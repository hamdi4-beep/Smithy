import glob
import json

from lib.tools.standard import *


class OpinionReport:

    def __init__(self, vendor, question, options):
        self.question = question
        self.options = options
        self.vendor = vendor
        self.num_samples = 100
        self.num_brains = 8
        self.report_dir = make_path_exist(relative_project_temp_path(), 'reports_json')

    def generate_report(self):
        stats = defaultdict(Counter)
        for brain in chaos_helper.samples(self.vendor.brains, self.num_brains):
            for i in range(self.num_samples):
                brain.read_text(self.question)
                result = brain.choice(self.options)
                stats[brain.name][result] += 1

        new_report = {}
        for brain, count in stats.items():
            report_data = {k: v for k, v in count.items()}
            report_data['timestamp'] = datetime.datetime.now().strftime(not_isoformat)
            new_report[brain] = report_data

        return new_report

    def aggregate_data(self, reports):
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

    def plot_graph(self, brain_times=None, brain_cumulative=None, filter_brains=None):
        seaborn.set_theme(context='poster', style='darkgrid')
        fig = plt.figure(figsize=(48, 32))

        for brain, data in brain_times.items():
            if filter_brains and brain not in filter_brains:
                continue
            data = sorted(data, key=lambda x: x['time'])

            for option in self.options:
                x_data = [datetime.datetime.strptime(item['time'], not_isoformat) for item in data]
                y_data_temp = [item[option] for item in data]
                y_data = np.cumsum(y_data_temp)

                seaborn.lineplot(x=x_data, y=y_data, sort=False, label=f'{brain} {option}')

        plt.xlabel('Time')
        plt.ylabel('Cumulative Sum of Choices')
        plt.legend(loc='lower left', ncol=9)
        fig_directory = make_path_exist(relative_project_temp_path(), 'posters')

        current_time_string = datetime.datetime.now().strftime(not_isoformat)
        filename = f'Opinion-Report-{current_time_string}.png'
        filename = f'{self.get_filename()}-{filename}'
        fig_filepath = os.path.join(fig_directory, filename)

        plt.savefig(fig_filepath, format='png', bbox_inches='tight', dpi=300)
        print(f'Saved figure to {fig_filepath}')
        return fig_filepath

    def get_filename(self):
        word_list = self.question.split()
        mid_word = word_list[len(word_list) // 2] if len(word_list) > 1 else word_list[0]
        filename = f'{mid_word}-{len(self.options)}'
        return filename

    def run(self, num_experiments=24, max_iterations=2400):
        for _ in range(num_experiments):
            reports = []

            for i in tqdm(range(chaos_helper.randint(1, max_iterations))):
                report = self.generate_report()

                current_time = datetime.datetime.now().strftime(not_isoformat)
                filename = f'reports-{current_time}.json'
                dump_json(report, filename=filename, path=self.report_dir)

            for file_name in glob.glob(os.path.join(self.report_dir, '*.json')):
                try:
                    with open(file_name, 'r') as f:
                        report = json.load(f)
                        reports.append(report)

                except json.JSONDecodeError:
                    print(f"File {file_name} is not a valid JSON.")

            brain_times, brain_cumulative = self.aggregate_data(reports)
            brain_samples = {x for x in chaos_helper.samples(list(brain_cumulative.keys()), self.num_brains)}
            self.plot_graph(filter_brains=brain_samples, brain_times=brain_times, brain_cumulative=brain_cumulative)


if __name__ == '__main__':
    vendor = BrainVendor(os.path.join(relative_project_temp_path(), 'brains'))
    question = "Are you happy?"
    options = ["Yes", "No", "Maybe", "What kind of question is that?", "I can't answer", "I don't know"]
    opinion_report = OpinionReport(vendor, question, options)
    opinion_report.run(max_iterations=256)
