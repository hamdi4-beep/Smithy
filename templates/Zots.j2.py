import os

import zots

if __name__ == "__main__":
    # Create an instance of the TemplateRenderer
    template_renderer = zots.TemplateRenderer(os.curdir)

    zot_dna = zots.DNA({'zotnumber': {{zotnumber + 1}}}, 'Zots.j2')
    zot = zots.Zot(template_renderer, zot_dna, 'zot{{ zotnumber+1}}.py')
    zot.save()
    print(f"Rendered template written to 'zot{{ zotnumber+1}}.py'.")
