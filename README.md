# The Prisoner's Dilemma: Interactive Game-Theory Simulator

An interactive Streamlit teaching application covering the classic Prisoner's Dilemma, payoff matrix, dominant strategy, Nash equilibrium, repeated interaction, strategy tournaments, sensitivity analysis, visualizations, and CSV exports.

## Application Preview

<p align="center">
  <img src="images/image_1.jpg"width="32%"/>
  <img src="images/image_2.jpg"width="32%"/>
  <img src="images/image_3.jpg"width="32%"/>
       alt="Prisoner's Dilemma"
       width="900">
</p>


## Features
- Interactive T, R, P, S payoff parameters and validation of the canonical inequalities.
- Payoff matrix and explanation of dominant strategy and one-shot Nash equilibrium.
- Single-round decisions for two players.
- Repeated play for 5–200 rounds, cumulative payoff plots, rolling cooperation rates, and round-log CSV export.
- Round-robin strategy tournament with reversed seats, leaderboard, cooperation rates, matchup heatmap, and CSV exports.
- Sensitivity plot for temptation payoff and downloadable data.

## Model
T is temptation (defect against cooperation), R is reward (mutual cooperation), P is punishment (mutual defection), and S is the sucker's payoff (cooperate against defection). A strict Prisoner's Dilemma satisfies:

`T > R > P > S` and `2R > T + S`.

Default example: `T=5, R=3, P=1, S=0`. The one-shot Nash equilibrium is (Defect, Defect), while mutual cooperation provides a higher joint payoff.

## Strategies
- Always Cooperate
- Always Defect
- Tit-for-Tat (cooperate first, then copy the opponent's previous action)
- Generous Tit-for-Tat (occasionally forgive a previous defection)
- Grim Trigger (cooperate until the opponent defects once, then defect permanently)
- Random (cooperate with a configurable probability)
- Pavlov / Win-Stay, Lose-Shift (simplified teaching rule)

The repeated game includes optional action noise: each player's intended action is independently flipped with the selected probability.

## Application Preview

<p align="center">
  <img src="images/image_4.jpg"width="70%"/>
       width="900">
</p>


<p align="center">
  <img src="images/image_5.jpg"width="32%"/>
  <img src="images/image_6.jpg"width="32%"/>
  <img src="images/image_7.jpg"width="32%"/>
       alt="Prisoner's Dilemma"
       width="900">
</p>

## Run locally
1. Install Python 3.9 or later.
2. Install packages: `pip install -r requirements.txt`
3. Run: `streamlit run app.py`
4. Open the local URL shown by Streamlit (usually `http://localhost:8501`).

## Deploy on Streamlit Community Cloud
Push `app.py`, `requirements.txt`, and `README.md` to GitHub. In Streamlit Community Cloud, create an app, select the repository and branch, set `app.py` as the main file, and deploy. Check build logs if dependencies or Python versions need adjustment.

## Teaching applications
Business rivalry and strategic competition; environmental sustainability and shared resources; cybersecurity investment and information sharing; international relations and arms control; supply-chain resilience and coordination; team projects and public goods. These are abstract analytical examples. In real markets, coordination among competitors can raise legal and regulatory concerns; this application is not advice to coordinate prices or engage in collusion.

## Limitations
Payoffs are illustrative utility values, not empirical measurements or currency. Results depend on the payoff ranking, strategy pool, number of rounds, random seed, forgiveness, and noise. The tournament is not a universal ranking. The app uses two players and two actions, and its Pavlov implementation is simplified. The sensitivity chart varies T while holding other payoffs fixed, so some values may not represent a strict Prisoner's Dilemma.

## Suggested extensions
Discount factors and uncertain horizons; evolutionary strategy dynamics; asymmetric payoffs; multi-player public-goods games; Bayesian beliefs and learning; custom strategies; classroom submissions; PDF experiment reports.

## Files
`app.py` — application; `requirements.txt` — dependencies; `README.md` — setup and overview; `Prisoners_Dilemma_App_Guide.docx` — comprehensive guide.
