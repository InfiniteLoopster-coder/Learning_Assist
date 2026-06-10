import os
import json
from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	EXASearchTool
)


from pydantic import BaseModel
from jambo import SchemaConverter


@CrewBase
class WeeklyLearningAssistantCrew:
    """WeeklyLearningAssistant crew"""

    
    @agent
    def topic_research_specialist(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["topic_research_specialist"],
            
            
            tools=[				EXASearchTool()],
            reasoning=True,
            max_reasoning_attempts=3,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.1,
                
            ),
            
        )
        
    
    @agent
    def resource_curator(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["resource_curator"],
            
            
            tools=[				EXASearchTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def study_plan_designer(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["study_plan_designer"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def document_formatter_publisher(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["document_formatter_publisher"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    

    
    @task
    def research_topic_analysis(self) -> Task:
        return Task(
            config=self.tasks_config["research_topic_analysis"],
            markdown=True,
            output_json=self._load_response_format("research_topic_analysis"),
            
        )
    
    @task
    def curate_learning_resources(self) -> Task:
        return Task(
            config=self.tasks_config["curate_learning_resources"],
            markdown=False,
            
            
        )
    
    @task
    def create_weekly_study_plan(self) -> Task:
        return Task(
            config=self.tasks_config["create_weekly_study_plan"],
            markdown=False,
            
            
        )
    
    @task
    def format_and_finalize_study_plan(self) -> Task:
        return Task(
            config=self.tasks_config["format_and_finalize_study_plan"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the WeeklyLearningAssistant crew"""

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,

            chat_llm=LLM(model="openai/gpt-4o-mini"),
        )


    def _load_response_format(self, name):
        with open(os.path.join(self.base_directory, "config", f"{name}.json")) as f:
            json_schema = json.loads(f.read())

        return SchemaConverter.build(json_schema)

