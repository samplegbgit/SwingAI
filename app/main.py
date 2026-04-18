from utils.loader import load_data
from analyzer import analyze_shots

data = load_data("../data/shots.csv")
analyze_shots(data)