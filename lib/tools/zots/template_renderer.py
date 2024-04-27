from jinja2 import Environment, FileSystemLoader


class TemplateRenderer:
    def __init__(self, template_directory):
        # Create a Jinja2 Environment
        self.env = Environment(loader=FileSystemLoader(template_directory))

    def render_template(self, template_name, **kwargs):
        # Load a template
        template = self.env.get_template(template_name)

        # Render the template with data
        output = template.render(**kwargs)
        return output
