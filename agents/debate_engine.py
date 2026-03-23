def debate(state):

    print("\n[Debate Engine] Running debate rounds...")

    rounds = []

    for i in range(len(state.pro_arguments)):

        pro = state.pro_arguments[i]
        con = state.con_arguments[i]

        rounds.append({
            "round": i + 1,
            "pro": pro,
            "con": con
        })

    state.debate_log = rounds

    return state