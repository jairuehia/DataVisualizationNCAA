# NCAA Women's Basketball: Biggest Game Gaps by Season
 
A Python data analysis project that explores NCAA Women's Basketball game results across multiple seasons, finds the most dominant matchups (largest point differences) in each season, and visualizes how those gaps compare over time.
 
<img width="1190" height="718" alt="Screenshot 2026-12-08 022443" src="https://github.com/user-attachments/assets/1e1996cf-86d8-41ea-8bd4-f86e1e567a1f" />
 
## What it does
 
- Loads team box score data from team_box.csv across the 2018–2026 seasons
- Calculates each team's points per game, points allowed per game, and average scoring margin
- Ranks the top 16 teams by scoring margin for each season
- Builds an interactive Altair chart with a season dropdown to compare the gaps
 
## Questions it answers
 
- Which games had the largest gaps of victory each season?
- Are blowouts getting bigger or smaller over time?
- How does the biggest gap in one season compare to the others?
- What team seems to be the most dominant? Which seems to lose by the most?

## How to utilize
 
1. Clone the repository:
```bash
git clone https://github.com/jairuehia/DataVisualizationNCAA.git
cd DataVisualizationNCAA
```
2. Install the dependencies:
```bash
pip install pandas matplotlib
```
3. Run the code to get the analysis:
```bash
python main.py
```
   The script prints the biggest gaps for each season and displays the plot.


## Author
 
**jairuehia**: [GitHub](https://github.com/jairuehia)
