"""
NCAA Women's Basketball: Dominance Gap Interactive Visualization
Dataset: SportsDataverse / wehoop team_box.csv
Dependencies: pandas, altair
"""

import altair as alt
import pandas as pd

# ==========================================
# 1. LOAD AND INSPECT DATASET
# ==========================================
csv_path = "team_box.csv"
df_raw = pd.read_csv(csv_path)

# ==========================================
# 2. DATA PROCESSING & AGGREGATION
# ==========================================
# Aggregate game-by-game records into team-season summary statistics
summary = (
    df_raw.groupby(
        [
            "season",
            "team_id",
            "team_display_name",
            "team_short_display_name",
        ]
    )
    .agg(
        games=("game_id", "count"),
        wins=("team_winner", lambda x: (x == True).sum()),
        ppg=("team_score", "mean"),
        opp_ppg=("opponent_team_score", "mean"),
        fg_pct=("field_goal_pct", "mean"),
        fg3_pct=("three_point_field_goal_pct", "mean"),
        ft_pct=("free_throw_pct", "mean"),
        total_assists=("assists", "sum"),
        total_turnovers=("turnovers", "sum"),
        total_rebounds=("total_rebounds", "sum"),
    )
    .reset_index()
)

# Filter for full Division I seasons (>= 20 games, seasons 2018-2026)
summary = summary[
    (summary["games"] >= 20) & (summary["season"] >= 2018)
].copy()

# Compute derived analytical metrics
summary["losses"] = summary["games"] - summary["wins"]
summary["record"] = (
    summary["wins"].astype(str) + "-" + summary["losses"].astype(str)
)
summary["win_pct"] = (
    summary["wins"] / summary["games"] * 100
).round(1)
summary["margin"] = (summary["ppg"] - summary["opp_ppg"]).round(1)
summary["ppg"] = summary["ppg"].round(1)
summary["opp_ppg"] = summary["opp_ppg"].round(1)
summary["fg_pct"] = summary["fg_pct"].round(1)
summary["fg3_pct"] = summary["fg3_pct"].round(1)
summary["team_label"] = (
    summary["team_short_display_name"] + " (" + summary["record"] + ")"
)

# ==========================================
# 3. INTERACTIVE CONTROLS & SELECTION
# ==========================================
available_seasons = sorted(summary["season"].unique().tolist(), reverse=True)

# 1. Dropdown widget
season_dropdown = alt.binding_select(
    options=available_seasons,
    name="Choose NCAA Season: "
)

# 2. Interactive scalar parameter with default value
season_param = alt.param(
    name="selected_season",
    value=2024,
    bind=season_dropdown
)

# 3. Filter using the parameter
base = (
    alt.Chart(summary)
    .transform_filter(alt.datum.season == season_param)
    .transform_window(
        rank="rank(margin)",
        sort=[alt.SortField("margin", order="descending")],
    )
    .transform_filter(alt.datum.rank <= 16)
)

# ==========================================
# 4. CHART LAYERS (DUMBBELL SPREAD ENCODING)
# ==========================================

# Layer 1: The Connecting Bar (The Dominance Gap)
gap_bars = base.mark_rule(size=6, color="#94a3b8").encode(
    y=alt.Y(
        "team_label:N",
        sort=alt.EncodingSortField("margin", order="descending"),
        title="Team (W-L Record)",
    ),
    x=alt.X(
        "opp_ppg:Q",
        title="Points Per Game (PPG)",
        scale=alt.Scale(zero=False),
    ),
    x2="ppg:Q",
)

# Layer 2: Defensive Points Allowed Marker (Red)
defense_points = base.mark_circle(size=130, color="#ef4444").encode(
    y=alt.Y(
        "team_label:N",
        sort=alt.EncodingSortField("margin", order="descending"),
    ),
    x="opp_ppg:Q",
    tooltip=[
        alt.Tooltip("team_display_name:N", title="Team"),
        alt.Tooltip("record:N", title="Record"),
        alt.Tooltip("opp_ppg:Q", title="Points Allowed (Defense)"),
        alt.Tooltip("margin:Q", title="Net Scoring Margin"),
    ],
)

# Layer 3: Offensive Points Scored Marker (Green)
offense_points = base.mark_circle(size=130, color="#10b981").encode(
    y=alt.Y(
        "team_label:N",
        sort=alt.EncodingSortField("margin", order="descending"),
    ),
    x="ppg:Q",
    tooltip=[
        alt.Tooltip("team_display_name:N", title="Team"),
        alt.Tooltip("record:N", title="Record"),
        alt.Tooltip("ppg:Q", title="Points Scored (Offense)"),
        alt.Tooltip("margin:Q", title="Net Scoring Margin"),
        alt.Tooltip("fg_pct:Q", title="Field Goal %"),
        alt.Tooltip("fg3_pct:Q", title="3-Point FG %"),
    ],
)

# Layer 4: Net Margin Numeric Text Callout
margin_text = base.mark_text(
    align="left",
    baseline="middle",
    dx=10,
    fontWeight="bold",
    fontSize=11,
    color="#0f172a",
).encode(
    y=alt.Y(
        "team_label:N",
        sort=alt.EncodingSortField("margin", order="descending"),
    ),
    x="ppg:Q",
    text=alt.Text("margin:Q", format="+.1f"),
)

# ==========================================
# 5. COMPOSE AND EXPORT DASHBOARD (Altair 5)
# ==========================================
final_chart = (
    (gap_bars + defense_points + offense_points + margin_text)
    .add_params(season_param)
    .properties(
        width=680,
        height=480,
        title=alt.TitleParams(
            text="NCAA Women's Basketball: Division I's Largest Point-Differential Gaps",
            subtitle=[
                "Red = Defensive Points Allowed | Green = Offensive Points Scored | Gap = Dominance Margin",
                "Data Source: Given NCAA Women's Basketball Data (team_box.csv)",
            ],
            fontSize=14,
            subtitleFontSize=11,
        ),
    )
)

output_filename = "wbb_dominance_gap.html"
final_chart.save(output_filename)
print(f"Visualization generated successfully! Saved as '{output_filename}'.")