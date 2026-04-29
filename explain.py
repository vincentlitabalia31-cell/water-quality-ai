def explain_water(ph, hardness, solids, chloramines, sulfate, conductivity, organic_carbon, trihalomethanes, turbidity):

    reasons = []

    if ph < 6.5 or ph > 8.5:
        reasons.append("pH imbalance")

    if hardness > 250:
        reasons.append("High hardness")

    if solids > 1000:
        reasons.append("High dissolved solids")

    if chloramines > 8:
        reasons.append("Excess chloramines")

    if sulfate > 400:
        reasons.append("High sulfate")

    if conductivity > 600:
        reasons.append("High conductivity")

    if organic_carbon > 15:
        reasons.append("High organic carbon")

    if trihalomethanes > 80:
        reasons.append("Chemical byproducts detected")

    if turbidity > 5:
        reasons.append("High turbidity")

    if not reasons:
        return "All parameters within safe range."

    return "\n".join(reasons)