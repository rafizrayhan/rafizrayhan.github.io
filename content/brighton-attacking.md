---
title: Who scored Brighton's goals in 2024/25?
short: My first Python project for the Sports Data Campus course. Brighton shared their goals around: three players scored 10 each, and their forwards scored at a slightly higher rate than the league's other forwards.
card: A first Python project: Brighton's scorers, goals by position, and their forwards against the league.
section: archive
image: brighton/scorers.png
data: FBref Premier League 2024/25 player statistics
tools: Python, pandas, Matplotlib, Seaborn
links: Code on GitHub|https://github.com/rafizrayhan/brighton-attacking-performance-analysis
---

Brighton & Hove Albion are one of the Premier League's great modern success stories. A club that was in the third tier in 2011 now competes regularly in the top half, has played in Europe, and is known for finding talented players before anyone else and selling them for big profits. In 2024/25 they had a new head coach, Fabian Hürzeler, who at 31 was the youngest permanent manager in Premier League history. They finished 8th, with 61 points.

This was my first Python project, a practice exercise for the Python module of the Sports Data Campus pre-master's course. The aim was simple: load a real football dataset, clean it, turn it into charts, and say something sensible about what the charts show. I picked Brighton because they're a team whose attack is often described as a collective, and I wanted to see if the numbers agreed.

I asked three questions about their 2024/25 league season:

1. **Who scored Brighton's goals?**
2. **From which positions did the goals come?**
3. **How did Brighton's forwards compare with the rest of the league's forwards?**

## The data

The data was a table of every Premier League player's season statistics in 2024/25, taken from FBref: 574 players, with their minutes, goals, assists, expected goals and more. Brighton used 32 players in the league that season.

## Goals from everywhere

![Brighton's top 10 league goalscorers in 2024/25.](brighton/scorers.png)

The first thing that stands out is that **no single player carried Brighton**. Three players finished joint top scorers, with **10 goals each**:

- **Danny Welbeck**, the veteran striker, in one of the best scoring seasons of his career.
- **Kaoru Mitoma**, the Japanese winger, mostly cutting in from the left.
- **João Pedro**, who played across the front line and was sold to Chelsea the following summer.

Between them, those three scored **30 of the club's 64 goals credited to players**. Behind them came Yankuba Minteh, a 20-year-old winger in his first Premier League season, with 6, and Georginio Rutter and Jack Hinshelwood with 5 each.

Hinshelwood is an interesting case. He's a young midfielder who also plays at full-back, and he scored his 5 goals from chances worth only 2.7 expected goals (xG). **Expected goals** measures the quality of a player's chances: the number of goals an average player would score from them. Scoring almost twice your xG is usually a sign of a good run of finishing that's unlikely to last, rather than a new goalscorer emerging.

The three top scorers, by contrast, scored almost exactly what their chances deserved: Welbeck 10 from 9.6 xG, Mitoma 10 from 9.2 and João Pedro 10 from 8.9. They weren't lucky. They got good chances and took them at a normal rate.

## Goals by position

![Brighton's goals by position.](brighton/positions.png)

Grouping players by their main position:

| Position | Share of goals |
|---|---|
| Forwards | 61% |
| Midfielders | 30% |
| Defenders | 9% |

That's a fairly typical split for a Premier League team. Forwards score most of the goals, midfielders chip in, and defenders add a few from set pieces. The midfield contribution is healthy, helped by Rutter, Hinshelwood and Carlos Baleba.

## Brighton's forwards against the league

![Goals per 90 minutes: Brighton's forwards against forwards at other clubs, for players with 900+ minutes.](brighton/boxplot.png)

The last question compared Brighton's forwards with forwards at every other club. To keep it fair, I only included forwards who played at least 900 minutes, about ten full matches, and compared **goals per 90 minutes** rather than total goals, so that regular starters and rotation players could be compared on the same basis.

| | Brighton | Other clubs |
|---|---|---|
| Forwards with 900+ minutes | 5 | 72 |
| Average goals per 90 | 0.34 | 0.32 |
| Middle value (median) | 0.35 | 0.31 |
| Spread (standard deviation) | 0.12 | 0.18 |

The chart above is a **box plot**. Each box shows where the middle half of players sit, the line inside it shows the middle value, and the whiskers show the full range.

Brighton's forwards scored at **a slightly higher rate than the league's other forwards**, and they were more consistent with each other: the gap between their best and worst scorer was smaller. But the league's best forwards scored at much higher rates than anyone at Brighton, up to 0.77 goals per 90 minutes.

The honest conclusion is that Brighton's forwards were good, not exceptional, and very evenly matched. That fits the picture from the first chart: a team that shared its goals around rather than relying on one star.

One caution: with only five Brighton forwards, these differences are small enough to be chance. This is a description, not proof.

## What I learned

This project was about the basics: filtering a dataset to one team, grouping and adding up numbers, and choosing the right chart for each question. A bar chart for a ranking. A pie chart for shares of a whole. A box plot for comparing two groups of different sizes.

It also showed me the limits of simple numbers. Goals tell you what happened, but not how good the chances were or how the team created them. That's why my later projects moved on to expected goals, shot data and event data, which can say much more about how a team actually plays.

## Limits

- **Goals only.** Goals per 90 doesn't account for the quality of chances or who takes the penalties.
- **Five Brighton forwards** is too few for firm conclusions.
- **Positions are broad.** A player listed as a midfielder might really play as a winger.
- **One season.**
- **Descriptive only.** It describes what happened; it doesn't test whether the differences are meaningful.
