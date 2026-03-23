def generate_arguments(state):

    print("\n[Argument Generator] Generating arguments...")

    topic = state.query

    state.pro_arguments = [
        f"{topic} has useful applications.",
        f"{topic} can provide benefits in many industries.",
        f"Research on {topic} is expanding."
    ]

    state.con_arguments = [
        f"{topic} may have limitations.",
        f"Costs related to {topic} could be high.",
        f"There may be risks in adopting {topic}."
    ]

    return state