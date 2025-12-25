import subprocess
import os
from pathlib import Path

def build_pdf(tex_file_path: str, output_dir: str = "output"):
    # compiles a tex file to pdf using pdflatex
    # returns the path to the generated pdf
    
    tex_path = Path(tex_file_path).resolve()
    out_path = Path(output_dir).resolve()
    out_path.mkdir(parents=True, exist_ok=True)
    
    # checking if pdflatex is installed
    try:
        subprocess.run(['pdflatex', '--version'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except FileNotFoundError:
        raise RuntimeError("pdflatex not found. please install mactex or texlive.")

    print(f"building pdf from {tex_path}...")
    
    # run pdflatex. cleaning up aux files is left for later/manual
    # running twice is common for latex references but for a one-page resume once might be enough.
    # we'll run it once for now.
    
    try:
        result = subprocess.run(
            ['pdflatex', '-interaction=nonstopmode', '-output-directory', str(out_path), str(tex_path)],
            check=True,
            capture_output=True,
            text=True
        )
        print("pdflatex finished successfully.")
    except subprocess.CalledProcessError as e:
        print("pdflatex failed:")
        print(e.stdout)
        print(e.stderr)
        raise RuntimeError("failed to build pdf")

    # construct expected pdf path
    pdf_filename = tex_path.with_suffix('.pdf').name
    return out_path / pdf_filename
