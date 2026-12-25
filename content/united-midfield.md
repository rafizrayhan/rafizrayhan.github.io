---
title: Where are the gaps in Man United's new midfield?
short: Manchester United's midfield had elite ball-winners and elite creators. What it lacked was one player who does both. Of five reported targets, Lamine Camara and Felix Nmecha came closest.
card: Elite ball-winners and elite creators, but no one who does both.
section: archive
image: united-midfield/current.png
data: FBref 2024/25 Big 5 player statistics (via Kaggle): midfielders with 900+ minutes
tools: Python, pandas, Seaborn
links: Code on GitHub|https://github.com/rafizrayhan/Man-United-Midfield-Analysis
---

For more than a decade, Manchester United's midfield has been a problem that every manager has tried to solve, and none quite has. Since the days of Paul Scholes and Michael Carrick, United have bought big names, tried new systems and promoted academy players, and still the same complaint comes back: the midfield doesn't control games.

In July 2026, United added two more midfielders in the same week: **Andrey Santos**, the young Brazilian who had a superb loan season at Strasbourg, and **Youri Tielemans** from Aston Villa. They joined a group that already included Manuel Ugarte, Bruno Fernandes and Kobbie Mainoo.

That's a lot of midfielders. **But does this midfield cover everything a top team needs, or are there still gaps? And which of the players United were linked with would fill them?**

## How a heatmap of percentiles works

To compare midfielders fairly, I used FBref's 2024/25 statistics and measured each player on **eight things midfielders do**, all per 90 minutes so that players with different playing time could be compared:

- **Defending:** tackles, interceptions, and the two combined.
- **Scoring and creating:** goals, assists and key passes (passes that lead directly to a shot).
- **Moving the ball forward:** progressive passes and progressive carries, which move the ball significantly towards the opponent's goal.

Each number is turned into a **percentile**: a score out of 100 showing how a player compares with others in the same position. A percentile of 90 means he did that thing more often than 90% of the comparison group. A percentile of 15 means he was in the bottom sixth.

For United's current midfield, the comparison group was **every midfielder in the Premier League and Ligue 1 with 900+ minutes: 117 players**. Ligue 1 is included because Santos played there.

## The current midfield

![United's midfielders on eight measures, as percentiles. Green is strong, red is weak.](united-midfield/current.png)

Reading the heatmap row by row tells a clear story.

**Two elite ball-winners.**

- **Andrey Santos** was in the 93rd percentile for tackles and, remarkably, the **94th for goals**. He scored 10 league goals in 2024/25, about four times the typical midfielder's rate.
- **Manuel Ugarte** was in the 96th percentile for tackles and the 97th for tackles and interceptions combined. Few midfielders in either league won the ball more.

**Two elite creators.**

- **Bruno Fernandes** was in the **100th percentile for key passes**, the best of all 117 midfielders, and the 97th for both assists and progressive passes. He also scored at the 89th percentile.
- **Youri Tielemans** was in the 89th percentile for key passes and assists and the 92nd for progressive passes.

**And one young player struggling.**

- **Kobbie Mainoo** was close to average defensively, but well below average going forward: **16th percentile for goals, 14th for assists, 22nd for progressive passes**. In the 2024/25 league season he didn't score or assist in more than 1,600 minutes.

## The gap

Look at the heatmap again and a pattern appears. Santos and Ugarte are green on the left (defending) and mixed on the right. Bruno and Tielemans are green on the right (attacking) and weak on the left. **No one is green on both sides.**

United have specialists. What's missing is a **box-to-box midfielder**: someone who wins the ball and also contributes going forward, so that the midfield doesn't have to pick between defending and attacking. Mainoo was expected to grow into that role, but his 2024/25 numbers suggest he isn't there yet.

Ugarte also shows how narrow some of these profiles are. He's elite at winning the ball, but in the bottom sixth for progressive passes and key passes. When he has the ball, he usually plays it safe. That's fine in a team with creators around him, but it means he can't be the player who links defence and attack.

## The reported targets

Next, I looked at five midfielders United were linked with in 2026. Because they play in different leagues, I compared them with **every midfielder in Europe's top five leagues** with 900+ minutes.

![Five reported targets on the same eight measures, compared with midfielders across the Big 5 leagues.](united-midfield/targets.png)

**Lamine Camara (Monaco)** had the most complete profile of the five. He was strong defensively (87th for tackles, 89th for tackles and interceptions combined) and excellent creatively (98th for assists, 90th for key passes). He's the closest thing on the list to the player United are missing.

**Felix Nmecha (Borussia Dortmund)** scored like a forward, at the 90th percentile for goals, and was strong at interceptions (85th). He's a genuine box-to-box goal threat, though less of a creator than Camara.

**Adam Wharton (Crystal Palace)** is a different kind of player. He's an excellent passer, in the 91st percentile for progressive passes and 87th for key passes, and good at reading the game (86th for interceptions). But he rarely scores (14th percentile) and rarely carries the ball forward himself (33rd). He builds play from deep rather than arriving in the box.

**Carlos Baleba (Brighton)** was excellent defensively, in the 94th percentile for interceptions and 88th for tackles and interceptions combined, but limited creatively (34th for progressive passes, 36th for key passes). He'd be another Ugarte-type ball-winner.

**Manu Koné (Roma)** was an elite ball-carrier, in the 91st percentile for progressive carries, but weak defensively (18th for tackles). A specialist, not the answer.

## What it means

United's midfield is elite in attack and elite in defence, but those qualities sit in different players. That can work, but it means the team's balance depends on picking the right combination every week, and if one specialist is missing, the midfield tips one way or the other.

Of the five reported targets, **Camara and Nmecha are the only ones whose profiles are balanced across both sides**. Camara is the more complete; Nmecha the bigger goal threat. Everyone else on the list either defends without creating, creates without scoring, or carries the ball without defending.

If United are going to add another midfielder, the data suggests it should be one who can do a bit of everything, not another specialist.

## Limits

- **Different leagues.** Comparing players across leagues with one set of percentiles is approximate. Five tackles per 90 in Ligue 1 isn't the same as five in the Premier League.
- **Eight measures** can't capture a midfielder's whole game: positioning, pressing, composure and leadership don't show up here.
- **One season.** A young player like Mainoo can change a lot from one year to the next.
