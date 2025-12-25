from agents.job_analyzer import JobAnalyzer
from agents.profile_matcher import ProfileMatcher
from agents.resume_generator import ResumeGenerator
from utils.file_io import read_file, save_file
from utils.pdf_builder import build_pdf
from pathlib import Path
import os

class Orchestrator:
    def __init__(self):
        self.job_analyzer = JobAnalyzer()
        self.profile_matcher = ProfileMatcher()
        self.resume_generator = ResumeGenerator()

    def run(self, job_path: str, context_path: str, template_path: str, output_path: str):
        # 1. read inputs
        print(f"reading inputs...")
        job_description = read_file(job_path)
        context = read_file(context_path)
        template = read_file(template_path)

        # 2. analyze job
        print("analyzing job description...")
        job_analysis = self.job_analyzer.analyze(job_description)
        print("job analysis done.")

        # 3. match profile
        print("matching profile to job...")
        tailored_content = self.profile_matcher.match(context, job_analysis)
        print("profile matching done.")

        # 4. generate resume latex
        print("generating latex...")
        resume_latex = self.resume_generator.generate_latex(template, tailored_content)
        
        # save latex file
        latex_path = Path(output_path).with_suffix('.tex')
        save_file(resume_latex, str(latex_path))
        print(f"saved latex to {latex_path}")

        # 5. build pdf
        print("building pdf...")
        try:
            pdf_path = build_pdf(str(latex_path), output_dir=str(Path(output_path).parent))
            print(f"success! resume generated at: {pdf_path}")
        except Exception as e:
            print(f"warning: pdf build failed, but latex was saved. error: {e}")
