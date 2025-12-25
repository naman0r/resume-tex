# Resume-Tex

Resume-Tex is a tool to generate a resume from a job description and a context file.


## Use cases



# Local Setup and reproduction

1. Either create a fork of this repo or clone this repo: 
`git clone https://github.com/namanrusia/resume-tex.git`


2. Install dependencies: 
`cd resume-tex && pip install -r requirements.txt`

3. Set up environment variables: 
`cp .env.example .env`

4. Enter your Gemini API key in the .env file: 
`GEMINI_API_KEY=your_api_key_here`

5. Run the tool using an example: 

```python
python src/main.py --job examples/job_description.txt \
                   --context examples/context.md \
                   --template examples/template.tex \
                   --output output/my_resume
```

6. (Reccomended) Create a personal/ folder, set up context.md with all of ur information (Agent by design will only edit work experiences and projects sections).
- `mkdir personal`
- `cp examples/context.md personal/context.md`
- `cp examples/template.tex personal/template.tex`
- replace template.tex by grabbing your resume's latex source

## Usage

```bash
python src/main.py --job <job_description> --context <context> --template <template> --output <output>
``` 
