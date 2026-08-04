import os
from datetime import datetime

from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML, CSS


def generate_pdf(results, folder):
    """
    Produce the PDF report from 'results' (the same dict than
    the one used forreport.txt) and save it in `folder`.
    """
    # templates/ is supposed to be on the same level as src/, to the root of the project
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    templates_dir = os.path.join(project_root, 'templates')

    env = Environment(loader=FileSystemLoader(templates_dir))
    template = env.get_template('report.html')

    html_content = template.render(
        results=results,
        generated_at=datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    )

    pdf_path = os.path.join(folder, 'report.pdf')
    css_path = os.path.join(templates_dir, 'report.css')

    # base_url=folder : resolve <img src="charts/...png"> of the template
    # stylesheets=[CSS(filename=css_path)] : resolve the css independantly of base_url
    base_url = os.path.abspath(folder) + os.sep
    HTML(string=html_content, base_url=base_url).write_pdf(
        pdf_path,
        stylesheets=[CSS(filename=css_path)]
    )

    print(f"Rapport PDF sauvegardé : {pdf_path}")
    return pdf_path