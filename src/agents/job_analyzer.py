from .base_agent import BaseAgent

class JobAnalyzer(BaseAgent):
    def analyze(self, job_description: str) -> str:
        prompt = f"""
        you are an expert tech recruiter. analyze the following job description.
        extract the key skills, requirements, and the "vibe" of the role.
        output a concise summary of what this job is looking for.
        focus on technical skills, soft skills, and any specific domain knowledge.
        
        job description:
        {job_description}
        """
        return self.generate(prompt)
