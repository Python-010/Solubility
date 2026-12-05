import random

cations = ("Magnesium", "Potassium", "Ammonium", "Sodium", "Lithium", "Lead", "Zinc", "Iron", "Silver", "Copper", "Barium")
anions = ("sulfate", "nitrate", "carbonate", "chloride", "hydroxide", "oxide")

def generate():
    cation = random.choice(cations)
    anion = random.choice(anions)
    salt = cation +" "+ anion

    if anion == "sulfate":
        if cation in {"Lead", "Barium", "Calcium"}:
            soluble = False
        else:
            soluble = True

    elif anion == "nitrate":
        soluble = True

    elif anion == "hydroxide" or anion == "oxide":
        if cation in {"Lithium", "Sodium", "Potassium", "Ammonium", "Calcium"}:
            soluble = True
        else:
            soluble = False

    elif anion == "chloride":
        if cation in {"Lead", "Silver"}:
            soluble = False
        else:
            soluble = True

    elif anion == "carbonate":
        if cation in {"Lithium", "Sodium", "Potassium", "Ammonium"}:
            soluble = True
        else:
            soluble = False

    return salt, soluble
