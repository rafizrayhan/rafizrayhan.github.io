---
title: Is Andrey Santos elite, or just good?
short: Andrey Santos scored 10 league goals from central midfield on loan at Strasbourg in 2024/25. Compared with 117 midfielders in two leagues, he was elite at two things that rarely go together: winning the ball and scoring.
card: Elite at winning the ball and at scoring, a rare combination.
section: archive
image: santos/radar.png
data: FBref 2024/25 player statistics (via Kaggle): 117 midfielders in Ligue 1 and the Premier League with 900+ minutes
tools: Python, mplsoccer
links: Code on GitHub|https://github.com/rafizrayhan/Andrey-Santos-Radar-Chart
---

Andrey Santos's career has had an unusual path. Chelsea signed him as a teenager from Vasco da Gama in Brazil in January 2023, and then, like many young players at Chelsea, sent him out on loan. He ended up at Strasbourg, a French club with the same owners as Chelsea, and in 2024/25 he had a breakout season there: **10 goals in 32 Ligue 1 appearances, from central midfield**.

Ten league goals is a lot for any midfielder. It's especially unusual for one who also spends much of his time winning the ball back. Seasons like that get players noticed, and in July 2026 Manchester United signed him.

But one good season can be misleading. A midfielder can score 10 goals through a hot run of finishing, a few penalties or a lucky deflection or two. **So is Santos actually elite, or just a good player who had a good season?** And if he is elite, at what?

## How I measured him

I compared Santos with every midfielder in **Ligue 1 and the Premier League** who played at least 900 minutes in 2024/25: **117 players**, 55 from France and 62 from England. Including the Premier League makes it a tougher comparison, and a more useful one for a club in England thinking about signing him.

I looked at six measures, all per 90 minutes: tackles, interceptions, tackles and interceptions combined, goals, progressive passes and key passes. Each is turned into a **percentile**: a score out of 100 showing what share of the 117 midfielders he beat. A percentile of 90 means he did that thing more often than 90% of them.

The radar below shows Santos's six percentiles. The shaded shapes behind show the average Ligue 1 midfielder and the average Premier League midfielder on the same scale, so you can see where he sits above or below a typical player.

![Santos's percentiles on six measures, against the average Ligue 1 and Premier League midfielder.](santos/radar.png)

## Two elite skills

Two spokes stand out.

**Tackles: 93rd percentile.** Santos made about 3.5 tackles per 90 minutes, against about 2.3 for the typical midfielder in the group. Only a handful of midfielders in either league won the ball more often.

**Goals: 94th percentile.** He scored about 0.32 goals per 90 minutes. The typical midfielder scored about 0.07. That's more than four times the usual rate.

On their own, neither is unique. There are plenty of elite ball-winners, and there are plenty of goalscoring midfielders. What's rare is **the combination**. Most elite defensive midfielders score at average rates, because they sit deep to protect the defence. Most goalscoring midfielders aren't elite at winning the ball, because they spend their time higher up the pitch. Santos did both.

That combination usually comes from a particular style of play: a midfielder who presses aggressively, wins the ball high up the pitch, and then keeps running forward into the box. Those players are valuable because they create chances out of nothing: a ball won near the opponent's area is often only a pass or two from a shot.

## A specialist, not an all-rounder

The other spokes tell a different story. His **interceptions, progressive passes and key passes were all close to the 50th percentile**: about average.

That matters. Santos doesn't build play from deep or set up chances for others any more than a typical midfielder. He isn't the player who receives the ball from the centre-backs and finds a pass through the lines. His value is specific: **winning the ball and finishing moves**.

## What it means

Santos is elite, but in a specific way. A team that signs him gets a midfielder who can win the ball and score, which few players can do. What it doesn't get is a playmaker.

So the right partner for him matters. He'd work best alongside a midfielder who creates: someone who can control possession and feed the forwards while Santos presses and arrives in the box. As it happens, the club that signed him also bought exactly that kind of player in the same week. My [Santos and Tielemans](../santos-tielemans/index.html) project looks at how well the two fit together.

## Limits

- **One season, on loan.** One strong season doesn't guarantee another, and goalscoring in particular is hard to repeat for midfielders.
- **Ligue 1, not the Premier League.** His numbers came against French opposition. The Premier League is faster and more physical, and his rates may drop.
- **Six measures only.** The radar doesn't show pressing, positioning, dribbling or passing accuracy.
