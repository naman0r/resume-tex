import click # really easy CLI took builder, kind of like typer
from orchestrator import Orchestrator
import os

@click.command()
@click.option('--job', '-j', required=True, help='Path to job description text file')
@click.option('--context', '-c', default='context.md', help='Path to user context markdown file')
@click.option('--template', '-t', default='template.tex', help='Path to latex template file')
@click.option('--output', '-o', default='output/resume', help='Base path for output files (without extension)')
def main(job, context, template, output):
    """
    ai resume tailor cli
    
    uses google genai to tailor your resume for a specific job description.
    """
    
    # check keys
    if not os.getenv("GEMINI_API_KEY") and not os.getenv("GOOGLE_API_KEY"):
        click.echo("error: GEMINI_API_KEY environment variable is not set.")
        return

    orch = Orchestrator()
    orch.run(job, context, template, output)

if __name__ == '__main__':
    main()
