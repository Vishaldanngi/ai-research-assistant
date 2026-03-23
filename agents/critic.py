def critic_agent(state):

    print("\n[Critic Agent] Evaluating debate quality...")

    total_arguments = len(state.pro_arguments) + len(state.con_arguments)

    if total_arguments < 4:
        state.critique = "Debate lacks depth."
        state.debate_score = 3

    elif total_arguments < 6:
        state.critique = "Debate quality is moderate."
        state.debate_score = 6

    else:
        state.critique = "Debate is balanced and informative."
        state.debate_score = 9

    return state