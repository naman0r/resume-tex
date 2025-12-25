from .base_agent import BaseAgent

class ProfileMatcher(BaseAgent):
    def match(self, context: str, job_analysis: str) -> str:
        prompt = f"""
        you are a career coach. given a user's extensive background context and a job analysis,
        select the most relevant experiences, projects, and skills to highlight.
        
        user context:
        {context}
        
        job analysis:
        {job_analysis}
        
        output a list of bullet points and sections that should go into the resume.
        prioritize impact and metrics. make sure to tailor the language to match the job description.
        """
        return self.generate(prompt)
