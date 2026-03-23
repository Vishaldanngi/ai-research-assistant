def synthesizer(state):

    print("\n[Synthesizer] Creating final report...")

    research_summary = ""

    # Loop through research notes
    for note in state.research_notes:

        if "link" in note:
            research_summary += f"{note['source']}: {note['content']} ({note['link']})\n"
        else:
            research_summary += f"{note['source']}: {note['content']}\n"

    debate_text = ""

    # Debate rounds
    for r in state.debate_log:
        debate_text += f"""
ROUND {r['round']}
Pro Agent: {r['pro']}
Con Agent: {r['con']}
"""

    report = f"""
=============================
RESEARCH REPORT
=============================

QUERY:
{state.query}

RESEARCH NOTES:
{research_summary}

PRO ARGUMENTS:
{state.pro_arguments}

CON ARGUMENTS:
{state.con_arguments}

DEBATE ROUNDS:
{debate_text}

FACT CHECKS:
{state.fact_checks}

CRITIQUE:
{state.critique}

CONCLUSION:
Further research is recommended for {state.query}.
"""

    state.final_report = report

    return state