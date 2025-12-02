import pandas as pd

def load_policy_data(base_path="data/"):
    df_policies = pd.read_csv(base_path + "policies.tsv", sep="\t")
    df_gov = pd.read_csv(base_path + "government_bodies.tsv", sep="\t")
    df_stake = pd.read_csv(base_path + "stakeholders.tsv", sep="\t")
    df_ind = pd.read_csv(base_path + "indicators.tsv", sep="\t")
    df_prog = pd.read_csv(base_path + "programs.tsv", sep="\t")
    df_energy = pd.read_csv(base_path + "energy_terms.tsv", sep="\t")

    return {
        "policies": df_policies["entity"].tolist(),
        "government": df_gov["entity"].tolist(),
        "stakeholders": df_stake["entity"].tolist(),
        "indicators": df_ind["entity"].tolist(),
        "programs": df_prog["entity"].tolist(),
        "energy_terms": df_energy["entity"].tolist()
    }
