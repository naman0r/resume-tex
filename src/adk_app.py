import google.adk
import os
import re
import asyncio
from google.adk import Agent
from google.adk.runners import InMemoryRunner
from google.genai import types
from tools.layout_tools import LayoutTools
from dotenv import load_dotenv

load_dotenv()

class ADKResumeApp:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("API Key not found")
        
        # Initialize Agents
        self.writer_agent = Agent(
            name="resume_writer",
            model="gemini-2.0-flash-exp",
            instruction="You are an expert Resume Writer. Your goal is to rewrite resume sections to be impactful and fit strict layout constraints.",
            tools=[LayoutTools.check_line_count, LayoutTools.check_char_counts]
        )
        
        self.analyzer_agent = Agent(
            name="job_analyzer",
            model="gemini-2.0-flash-exp",
            instruction="You are an expert Tech Recruiter. Analyze job descriptions."
        )
        
        self.matcher_agent = Agent(
            name="profile_matcher",
            model="gemini-2.0-flash-exp",
            instruction="You are a Career Coach. Select the best experience from the user's history."
        )

    def _run_agent(self, agent: Agent, prompt: str) -> str:
        """Helper to run a single agent and get text output"""
        runner = InMemoryRunner(agent=agent)
        
        # Create session explicitly
        # Using asyncio.run to call async create_session methods
        asyncio.run(runner.session_service.create_session(
            user_id="cli_user", 
            session_id="session_1",
            app_name=runner.app_name
        ))
        
        message = types.Content(parts=[types.Part(text=prompt)])
        
        response_text = ""
        for event in runner.run(user_id="cli_user", session_id="session_1", new_message=message):
            # Collect text from content parts
            if hasattr(event, 'content') and event.content:
                 for part in event.content.parts:
                     if part.text:
                         response_text += part.text
        
        return response_text

    def run(self, job_text: str, context_text: str, template_text: str) -> str:
        """
        Runs the multi-agent workflow
        """
        
        # 1. Job Analyzer
        print("Analyzing Job Description...")
        job_analysis = self._run_agent(
            self.analyzer_agent,
            f"Analyze this job description and extract key requirements:\n{job_text}"
        )

        # 2. Profile Matcher
        print("Matching Profile...")
        matcher_prompt = f"""
        Task: Select top relevant experiences and projects.
        Job Analysis: {job_analysis}
        User Context: {context_text}
        Output: A summary of selected items to include.
        """
        selection = self._run_agent(self.matcher_agent, matcher_prompt)
        
        # Human-in-the-Loop: Review Selection
        from utils.input_utils import get_interactive_input, confirm_action
        print("\n--- AI Selection Review ---")
        print(selection)
        if confirm_action("Do you want to edit the selected experiences?"):
            edited_selection = get_interactive_input(selection)
            if edited_selection:
                selection = edited_selection

        
        # 3. Resume Writer
        print("Writing Resume...")
        writer_prompt = f"""
        Task: Generate LaTeX content for 'Experience' and 'Project' sections.
        Template: {template_text}
        Selected Content: {selection}
        
        Constraints:
        - Max 4 bullets per job.
        - Max 6 lines total per job.
        - IMMUTABLE: Do not change Header, Education, Skills sections (keep as exactly as in template).
        - Replace 'Experience' and 'Project' sections with your tailored content.
        - Output the COMPLETE compilable LaTeX document (start with \\documentclass).
        - Ensure special common characters like '#' or '&' are properly escaped in LaTeX (e.g., 'C\\#', 'C\\&') if they appear in the text.
        
        Use your tools to check line counts and char counts before finalizing!
        """
        resume_latex = self._run_agent(self.writer_agent, writer_prompt)
        
        # Clean markdown
        # robustly extract latex code block
        match = re.search(r"```(?:latex)?\s*(.*?)\s*```", resume_latex, re.DOTALL)
        if match:
            latex = match.group(1).strip()
        else:
            # Fallback: find document boundaries
            start_idx = resume_latex.find(r"\documentclass")
            end_idx = resume_latex.find(r"\end{document}")
            if start_idx != -1 and end_idx != -1:
                latex = resume_latex[start_idx : end_idx + len(r"\end{document}")]
            else:
                latex = resume_latex.replace("```latex", "").replace("```", "").strip()
        
        return latex
