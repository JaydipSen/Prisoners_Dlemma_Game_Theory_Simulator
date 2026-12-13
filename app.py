import random
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Prisoner's Dilemma Simulator", page_icon="🤝", layout="wide")
ACTIONS = ["Cooperate", "Defect"]

def valid_pd(T, R, P, S):
    return T > R > P > S and 2 * R > T + S

def payoff(a, b, T, R, P, S):
    if a == "Cooperate" and b == "Cooperate": return R, R
    if a == "Cooperate" and b == "Defect": return S, T
    if a == "Defect" and b == "Cooperate": return T, S
    return P, P

def choose(strategy, own, other, rng, T, R, P, S, forgiveness, random_prob):
    if strategy == "Always Cooperate": return "Cooperate"
    if strategy == "Always Defect": return "Defect"
    if strategy == "Tit-for-Tat": return "Cooperate" if not other else other[-1]
    if strategy == "Generous Tit-for-Tat":
        if not other or other[-1] == "Cooperate": return "Cooperate"
        return "Cooperate" if rng.random() < forgiveness else "Defect"
    if strategy == "Grim Trigger": return "Defect" if "Defect" in other else "Cooperate"
    if strategy == "Random": return "Cooperate" if rng.random() < random_prob else "Defect"
    if strategy == "Pavlov (Win-Stay, Lose-Shift)":
        if not own: return "Cooperate"
        last_payoff, _ = payoff(own[-1], other[-1], T, R, P, S)
        if last_payoff in (T, R): return own[-1]
        return "Defect" if own[-1] == "Cooperate" else "Cooperate"
    return "Defect"

def simulate(s1, s2, rounds, T, R, P, S, seed=1, forgiveness=.1, random_prob=.5, noise=0):
    rng, h1, h2, rows = random.Random(seed), [], [], []
    total1 = total2 = 0
    for r in range(1, rounds + 1):
        a1 = choose(s1, h1, h2, rng, T, R, P, S, forgiveness, random_prob)
        a2 = choose(s2, h2, h1, rng, T, R, P, S, forgiveness, random_prob)
        if rng.random() < noise: a1 = "Defect" if a1 == "Cooperate" else "Cooperate"
        if rng.random() < noise: a2 = "Defect" if a2 == "Cooperate" else "Cooperate"
        p1, p2 = payoff(a1, a2, T, R, P, S)
        total1 += p1; total2 += p2
        h1.append(a1); h2.append(a2)
        rows.append({"Round":r,"Player 1 strategy":s1,"Player 2 strategy":s2,
                     "Player 1 action":a1,"Player 2 action":a2,
                     "Player 1 payoff":p1,"Player 2 payoff":p2,
                     "Player 1 cumulative":total1,"Player 2 cumulative":total2})
    return pd.DataFrame(rows)

def tournament(strategies, rounds, T, R, P, S, seed, forgiveness, random_prob, noise):
    rng = random.Random(seed); matches = []
    for i, x in enumerate(strategies):
        for y in strategies[i:]:
            seats = [(x,y)] if x == y else [(x,y),(y,x)]
            for a,b in seats:
                df = simulate(a,b,rounds,T,R,P,S,rng.randint(0,10**9),forgiveness,random_prob,noise)
                matches.append({"Player 1":a,"Player 2":b,
                    "Player 1 total":df["Player 1 payoff"].sum(),
                    "Player 2 total":df["Player 2 payoff"].sum(),
                    "Player 1 cooperation":(df["Player 1 action"]=="Cooperate").mean(),
                    "Player 2 cooperation":(df["Player 2 action"]=="Cooperate").mean()})
    m = pd.DataFrame(matches); rows=[]
    for s in strategies:
        score=coop=appear=0
        for _,r in m.iterrows():
            if r["Player 1"] == s:
                score += r["Player 1 total"]; coop += r["Player 1 cooperation"]; appear += 1
            if r["Player 2"] == s:
                score += r["Player 2 total"]; coop += r["Player 2 cooperation"]; appear += 1
        rows.append({"Strategy":s,"Total payoff":score,
                     "Average payoff per round":score/(appear*rounds) if appear else 0,
                     "Average cooperation rate":coop/appear if appear else 0,"Matches":appear})
    return pd.DataFrame(rows).sort_values("Total payoff",ascending=False),m

st.title("🤝 The Prisoner's Dilemma: Interactive Game-Theory Simulator")
st.caption("Explore strategic incentives, Nash equilibrium, repeated interaction, and the evolution of cooperation.")
with st.sidebar:
    st.header("Game parameters")
    T=st.number_input("Temptation payoff (T)",value=5.0,step=.5)
    R=st.number_input("Reward for mutual cooperation (R)",value=3.0,step=.5)
    P=st.number_input("Punishment for mutual defection (P)",value=1.0,step=.5)
    S=st.number_input("Sucker's payoff (S)",value=0.0,step=.5)
    valid=valid_pd(T,R,P,S)
    if valid: st.success("Canonical Prisoner's Dilemma conditions are satisfied.")
    else: st.warning("Values do not satisfy T > R > P > S and 2R > T + S. Results remain calculable, but this may not be a strict Prisoner's Dilemma.")
    st.caption("Default example: T=5, R=3, P=1, S=0.")
tabs=st.tabs(["Overview & payoff matrix","Play one round","Repeated game","Strategy tournament","Sensitivity & export"])

with tabs[0]:
    st.subheader("What is the Prisoner's Dilemma?")
    st.write("Two players independently choose Cooperate or Defect. Defection is individually attractive regardless of the opponent's action, yet mutual cooperation produces a better joint outcome than mutual defection.")
    st.latex(r"T > R > P > S \\quad \\text{and} \\quad 2R > T+S")
    st.write("T = temptation payoff; R = reward for mutual cooperation; P = punishment for mutual defection; S = sucker's payoff.")
    st.markdown("**Payoff matrix: (Player 1, Player 2)**")
    st.table(pd.DataFrame([[f"({R:g}, {R:g})",f"({S:g}, {T:g})"],
                           [f"({T:g}, {S:g})",f"({P:g}, {P:g})"]],
                          index=["Player 1: Cooperate","Player 1: Defect"],
                          columns=["Player 2: Cooperate","Player 2: Defect"]))
    if valid:
        st.success(f"Defect is dominant for both players. The one-shot Nash equilibrium is (Defect, Defect), with payoffs ({P:g}, {P:g}). Mutual cooperation gives ({R:g}, {R:g}).")
    else:
        st.info("The canonical equilibrium conclusion requires the standard payoff inequalities. Inspect the selected payoffs before interpreting the game.")
    st.write("The equilibrium is individually stable: neither player can improve by changing their own action alone. However, mutual cooperation yields a higher joint payoff when 2R > 2P.")

with tabs[1]:
    st.subheader("Play a single round")
    c1,c2=st.columns(2)
    a1=c1.radio("Player 1 decision",ACTIONS,horizontal=True)
    a2=c2.radio("Player 2 decision",ACTIONS,horizontal=True)
    p1,p2=payoff(a1,a2,T,R,P,S)
    x,y,z=st.columns(3); x.metric("Player 1 payoff",f"{p1:g}"); y.metric("Player 2 payoff",f"{p2:g}"); z.metric("Combined payoff",f"{p1+p2:g}")
    st.write(f"Outcome: **{a1} / {a2}**.")
    if a1==a2=="Cooperate": st.info("Mutual cooperation: both receive R.")
    elif a1!=a2: st.warning("One player defects and receives T; the cooperator receives S.")
    else: st.warning("Mutual defection: both receive P.")

with tabs[2]:
    st.subheader("Repeated interaction")
    strategies=["Always Cooperate","Always Defect","Tit-for-Tat","Generous Tit-for-Tat","Grim Trigger","Random","Pavlov (Win-Stay, Lose-Shift)"]
    c1,c2,c3=st.columns(3)
    s1=c1.selectbox("Player 1 strategy",strategies,key="r1")
    s2=c2.selectbox("Player 2 strategy",strategies,index=2,key="r2")
    rounds=c3.slider("Number of rounds",5,200,50,5)
    c4,c5,c6=st.columns(3)
    seed=c4.number_input("Random seed",0,999999,42)
    forgiveness=c5.slider("Generous Tit-for-Tat forgiveness",0.0,1.0,.1,.05)
    random_prob=c6.slider("Random strategy cooperation probability",0.0,1.0,.5,.05)
    noise=st.slider("Action error / noise probability",0.0,.5,0.0,.01,help="Each intended action is independently flipped with this probability.")
    df=simulate(s1,s2,rounds,T,R,P,S,int(seed),forgiveness,random_prob,noise)
    x,y,z=st.columns(3); x.metric("Player 1 total",f"{df['Player 1 payoff'].sum():.0f}"); y.metric("Player 2 total",f"{df['Player 2 payoff'].sum():.0f}"); z.metric("Joint total",f"{df['Player 1 payoff'].sum()+df['Player 2 payoff'].sum():.0f}")
    melted=df.melt("Round",["Player 1 cumulative","Player 2 cumulative"],"Player","Cumulative payoff")
    st.plotly_chart(px.line(melted,x="Round",y="Cumulative payoff",color="Player",markers=True,title="Cumulative payoff by round"),use_container_width=True)
    rolling=pd.DataFrame({"Round":df["Round"],"Player 1":(df["Player 1 action"]=="Cooperate").rolling(5,min_periods=1).mean(),"Player 2":(df["Player 2 action"]=="Cooperate").rolling(5,min_periods=1).mean()})
    st.plotly_chart(px.line(rolling.melt("Round",var_name="Player",value_name="Cooperation rate"),x="Round",y="Cooperation rate",color="Player",title="Cooperation over time (5-round rolling rate)"),use_container_width=True)
    st.dataframe(df,use_container_width=True,hide_index=True)
    st.download_button("Download repeated-game log (CSV)",df.to_csv(index=False).encode(), "prisoners_dilemma_repeated_game.csv","text/csv")

with tabs[3]:
    st.subheader("Strategy tournament")
    st.write("Each distinct pair plays twice with player positions reversed; each strategy also plays itself once.")
    selected=st.multiselect("Strategies in tournament",strategies,default=strategies[:6])
    trounds=st.slider("Rounds per match",5,200,40,5)
    tseed=st.number_input("Tournament seed",0,999999,7)
    tnoise=st.slider("Tournament action error probability",0.0,.5,0.0,.01)
    if len(selected)>=2:
        scores,matches=tournament(selected,trounds,T,R,P,S,int(tseed),forgiveness,random_prob,tnoise)
        st.markdown("**Leaderboard**"); st.dataframe(scores,use_container_width=True,hide_index=True)
        st.plotly_chart(px.bar(scores,x="Strategy",y="Total payoff",color="Strategy",title="Tournament total payoff"),use_container_width=True)
        st.plotly_chart(px.bar(scores,x="Strategy",y="Average cooperation rate",color="Strategy",range_y=[0,1],title="Average cooperation rate"),use_container_width=True)
        pivot=matches.pivot_table(index="Player 1",columns="Player 2",values="Player 1 total",aggfunc="mean")
        st.plotly_chart(px.imshow(pivot,text_auto=True,aspect="auto",title="Player 1 payoff by matchup"),use_container_width=True)
        st.download_button("Download leaderboard (CSV)",scores.to_csv(index=False).encode(),"tournament_leaderboard.csv","text/csv")
        st.download_button("Download match results (CSV)",matches.to_csv(index=False).encode(),"tournament_matches.csv","text/csv")
    else: st.info("Select at least two strategies.")

with tabs[4]:
    st.subheader("Sensitivity analysis")
    st.write("Change the temptation payoff conceptually while holding R, P, and S fixed.")
    vals=np.linspace(min(S,P,R)-1,max(T,R,P,S)+5,30)
    sens=pd.DataFrame({"Temptation payoff (T)":vals,"Both cooperate (2R)":2*R,"Both defect (2P)":2*P,"One defects (T+S)":vals+S})
    fig=go.Figure()
    for col in sens.columns[1:]: fig.add_trace(go.Scatter(x=sens.iloc[:,0],y=sens[col],mode="lines",name=col))
    fig.update_layout(title="Combined payoff comparison as T changes",xaxis_title="Temptation payoff (T)",yaxis_title="Combined payoff")
    st.plotly_chart(fig,use_container_width=True)
    st.write("The standard social-efficiency condition is 2R > T + S. Some sensitivity values may no longer satisfy the canonical Prisoner's Dilemma inequalities.")
    st.download_button("Download sensitivity data (CSV)",sens.to_csv(index=False).encode(),"sensitivity_data.csv","text/csv")

st.divider()
st.caption("Educational simulation with illustrative utility values. Business examples are not recommendations to coordinate prices or engage in collusion.")
