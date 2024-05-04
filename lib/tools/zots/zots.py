import os

import lib.tools.file_tools.files as file_tools
# Our imports
from lib.tools.zots.dna import DNA
from lib.tools.zots.template_renderer import TemplateRenderer


class Zot:
    def __init__(self, template_renderer, dna, output_file=None):
        self.template_renderer = template_renderer
        self.dna = dna
        self.output_file = output_file

    def render(self):
        rendered_template = self.template_renderer.render_template(
            template_name=self.dna.template_name,
            **self.dna.state
        )
        return rendered_template

    def save(self):
        if self.output_file is None:
            self.output_file = input("Please enter filename to save to.")
        with open(self.output_file, 'w') as file:
            file.write(self.render())


if __name__ == "__main__":
    file_tools.change_to_project_root()
    # Example usage
    templates_path = 'templates'
    template_renderer = TemplateRenderer(templates_path)
    # Defining DNA outside of the zot allows us to mutate it and re-render the zot
    zot_dna = DNA({'zotnumber': 2}, 'Zots.j2.py')
    # Set up the output file
    output_directory = 'tmp/zots'
    filename = f'zot_{zot_dna.state['zotnumber']}.py'
    file_tools.upsert_path(output_directory)
    output_filepath = os.path.join(output_directory, filename)

    zot = Zot(template_renderer, zot_dna, output_filepath)
    zot.save()
    print(f"Rendered template written to '{filename}'.")
