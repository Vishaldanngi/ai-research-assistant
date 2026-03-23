def fact_checker(state):

    print("\n[Fact Checker] Checking claims...")

    checks = []

    for arg in state.pro_arguments + state.con_arguments:

        checks.append({
            "claim": arg,
            "status": "Unverified",
            "source": "Research notes"
        })

    state.fact_checks = checks

    return state