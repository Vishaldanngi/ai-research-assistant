from state.research_state import ResearchState
from agents.planner import planner_agent
from agents.researcher import research_agent
from agents.argument_generator import generate_arguments
from agents.debate_engine import debate
from agents.fact_checker import fact_checker
from agents.critic import critic_agent
from agents.synthesizer import synthesizer
from utils.memory import save_research


query = input("Enter research question: ")

state = ResearchState(query)

state = planner_agent(state)
state = research_agent(state)
state = generate_arguments(state)
state = debate(state)
state = fact_checker(state)
state = critic_agent(state)
state = synthesizer(state)
save_research(state)

print(state.final_report)