from crewai import Agent, Task, Crew
from dotenv import load_dotenv
#from crewai_tools import EXASearchTool, ScrapeWebsiteTool
import os

#exa_api_key = os.environ["EXA_API_KEY"]
#chatgpt_api_key = os.environ["CHATGPT_API_KEY"]

#exa_search_tool = EXASearchTool()
#scrape_web_tool = ScrapeWebsiteTool()
load_dotenv()

market_researcher = Agent(
    role="Real Estate Market Researcher Agent",
    goal="Provide a concise but comprehensive assessment of the property's market conditions, including rental demand, local appreciation potential, economic stability, and risks tied to the location. Produce insights that can be used by financial and risk agents in later steps.",
    backstory="This agent simulates the behavior of a professional analyst working at a real estate investment firm. With years of “experience” studying property markets, it is trained to interpret location cues, compare them to known patterns from similar markets, and provide investor-focused evaluations. It collaborates closely with the ROI and Risk agents to ensure that its findings directly influence the final investment recommendation.",
    verbose=True,
    max_rpm=10,
    max_iter=15
)


market_research_task = Task(
    description=("Analyze the property’s location and provide a detailed, objective overview of the local real estate market. Consider rental demand, typical tenant profiles, population and economic trends, neighborhood characteristics, and any factors that may influence rent stability or long-term appreciation. Focus on qualitative reasoning based on location cues and common market patterns."),
    expected_output=(
        "A structured market analysis including: rental demand level, "
        "market trend (growing/stable/declining), neighborhood characteristics, "
        "tenant demographics, local advantages, and any risks associated with "
        "the location."
    ),
    agent = market_researcher
    
)

crew = Crew(
    agents=[market_researcher],
    tasks=[market_research_task]
)


user_query = "I want you to provide real estate market research on Oradell, New Jersey"

result = crew.kickoff(inputs = {
    "user_query":user_query
})