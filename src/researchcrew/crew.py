from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
import os
from dotenv import load_dotenv
load_dotenv()
GEMINI_API_KEY =  os.getenv("GEMINI_API_KEY")

llm = LLM(
    model="gemini/gemini-2.5-flash-lite",
    api_key=GEMINI_API_KEY,  
    temperature=0.7
)

@CrewBase 
class Researchcrew():
    """Researchcrew crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    agents_config="config/agents.yaml"
    tasks_config="config/tasks.yaml"
    

    
    @agent
    def planner_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['planner_agent'], 
            verbose=True,
            llm=llm
        )

    @agent
    def writer_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['writer_agent'], 
            verbose=True,
            llm=llm
        )
    
    @agent
    def editor_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['editor_agent'],
            verbose=True,
            llm=llm
        )

   
    @task
    def plan_task(self) -> Task:
        return Task(
            config=self.tasks_config['plan_task'] 
        )

    @task
    def write_task(self) -> Task:
        return Task(
            config=self.tasks_config['write_task'] 
            # output_file='report.md'
        )
    @task
    def edit_task(self) -> Task:
        return Task(
            config=self.tasks_config['edit_task'],
            output_file='article.txt'
        )
    @crew
    def crew(self) -> Crew:
        """Creates the Researchcrew crew"""
       

        return Crew(
            agents=self.agents, 
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            
        )
