import click
import os
from pathlib import Path
from utils.file_io import read_file, save_file
from utils.pdf_builder import build_pdf
from adk_app import ADKResumeApp

@click.group()
def cli():
    """AI Resume Tailor CLI"""
    pass

@cli.command()
@click.option('--job', '-j', help='Path to job description file')
@click.option('--context', '-c', default='context.md', help='Path to context file')
@click.option('--template', '-t', default='template.tex', help='Path to template file')
@click.option('--output', '-o', default='output/resume', help='Output path')
def generate(job, context, template, output):
    """Generate a tailored resume"""
    
    # Interactive Input for Job Description
    job_text = ""
    if job:
        job_text = read_file(job)
    else:
        from utils.input_utils import get_interactive_input
        # Open editor if no file provided
        job_text = get_interactive_input("Paste Job Description Here")
        if not job_text:
            click.echo("No job description provided. Exiting.")
            return

    # Check for personal folder defaults
    if context == 'context.md' and not os.path.exists(context):
        if os.path.exists('personal/context.md'):
            click.echo("Using 'personal/context.md'")
            context = 'personal/context.md'
    
    if template == 'template.tex' and not os.path.exists(template):
        if os.path.exists('personal/template.tex'):
            click.echo("Using 'personal/template.tex'")
            template = 'personal/template.tex'

    # Read other files
    try:
        context_text = read_file(context)
        template_text = read_file(template)
    except Exception as e:
        click.echo(f"Error reading files: {e}")
        return

    # Run ADK App
    click.echo("Running AI agents...")
    try:
        app = ADKResumeApp()
        latex_content = app.run(job_text, context_text, template_text)
        
        # Save and Build
        out_path = Path(output)
        tex_path = out_path.with_suffix('.tex')
        save_file(latex_content, str(tex_path))
        click.echo(f"LaTeX saved to {tex_path}")
        
        pdf_path = build_pdf(str(tex_path), output_dir=str(out_path.parent))
        click.echo(f"PDF built at {pdf_path}")
        
    except Exception as e:
        click.echo(f"Error: {e}")

if __name__ == '__main__':
    cli()
