from .base_agent import BaseAgent

class ResumeGenerator(BaseAgent):
    def generate_latex(self, template: str, tailored_content: str) -> str:
        prompt = f"""
        you are a latex expert. i will give you a latex template and some tailored content.
        your job is to fill in the template with the content.
        do not change the structure or styling of the template, only the text content.
        ensure the latex code is valid and compiles.
        
        template:
        {template}
        
        tailored content:
        {tailored_content}
        
        output ONLY the raw latex code. no markdown code blocks, just the latex.
        """
        response = self.generate(prompt)
        
        # strip markdown code blocks if the model includes them
        cleaned_response = response.replace("```latex", "").replace("```", "").strip()
        return cleaned_response
