from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from pydantic import BaseModel, Field
from crewai_tools import SerperDevTool
from crewai.agents.agent_builder.base_agent import BaseAgent

# ---------------------------------------------------------------------------
# Pydantic models for structured output
# ---------------------------------------------------------------------------

class TrendingCompany(BaseModel):
    name: str = Field(description="Company Name")
    ticker: str = Field(description="Stock Ticker Symbol")
    reason: str = Field(description="Reason this company is trending in the news")

class TrendingCompanyList(BaseModel):
    companies: list[TrendingCompany] = Field(description="List of companies trending in the news")

class TrendingCompanyResearch(BaseModel):
    name: str = Field(description="Company name")
    market_position: str = Field(description="Current market position and competitive analysis")
    future_outlook: str = Field(description="Future outlook and growth prospects")
    investment_potential: str = Field(description="Investment potential and suitability for investment")

class TrendingCompanyResearchList(BaseModel):
    research_list: list[TrendingCompanyResearch] = Field(description="Comprehensive research on all trending companies")


# ---------------------------------------------------------------------------
# Explicit LLM that bypasses CrewAI's provider-prefix parsing.
#
# Because the model ID contains a "/" (e.g. "meta-llama/llama-4-scout-..."),
# CrewAI normally tries to interpret the part before "/" as a LiteLLM provider
# and strips it.  By passing provider="openai" we tell the LLM factory to
# send the full model string straight to the OpenAI-compatible endpoint
# (which for us is Groq via OPENAI_BASE_URL).
# ---------------------------------------------------------------------------

crew_llm = LLM(
    model="meta-llama/llama-4-scout-17b-16e-instruct",
    provider="openai",
)

# ---------------------------------------------------------------------------

@CrewBase
class StockPicker():
    """StockPicker crew"""

    agents: list[BaseAgent]
    tasks: list[Task]

    @agent
    def trending_company_finder(self) -> Agent:
        return Agent(
            config=self.agents_config['trending_company_finder'],
            tools=[SerperDevTool()],
            llm=crew_llm,
        )

    @agent
    def financial_researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['financial_researcher'],
            tools=[SerperDevTool()],
            llm=crew_llm,
        )

    @agent
    def stock_picker(self):
        return Agent(
            config=self.agents_config["stock_picker"],
            tools=[SerperDevTool()],
            llm=crew_llm,
        )

    @task
    def find_trending_companies(self) -> Task:
        return Task(
            config=self.tasks_config['find_trending_companies'],
        )

    @task
    def research_trending_companies(self) -> Task:
        return Task(
            config=self.tasks_config['research_trending_companies'],
        )

    @task
    def pick_best_company(self) -> Task:
        return Task(
            config=self.tasks_config['pick_best_company'],
        )

    @crew
    def crew(self) -> Crew:
        """Creates the StockPicker crew"""

        manager = Agent(
            config=self.agents_config['manager'],
            allow_delegation=True,
            llm=crew_llm,
        )

        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.hierarchical,
            verbose=True,
            manager_agent=manager,
        )