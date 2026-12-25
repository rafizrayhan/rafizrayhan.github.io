---
title: Who should Man United buy up front?
short: Starting from 142 young forwards, a data shortlist of strikers United could realistically buy. Three names hold up under every test: Georges Mikautadze, Folarin Balogun and Jonathan Burkardt.
card: From 142 young forwards to a realistic top 10. Three names survive every test.
section: recruitment
image: mufc-striker/top10.png
data: FBref 2025/26 and Understat 2022/23 to 2024/25 season data (via Kaggle), with prices, wages and contracts from public reports as of November 2026
tools: Python
links: Code on GitHub|https://github.com/rafizrayhan/mufc-striker-recruitment
---

Manchester United need goals. That's been true for years, and it's the first thing anyone says when the conversation turns to the next transfer window. The harder part is deciding who to buy.

Big-name strikers cost a fortune and often come with big-name problems: huge wages, long contracts and pressure from the first day. Cheap strikers from smaller leagues are a gamble. And every summer, the same few names get linked with every big club, which pushes their prices even higher.

So I set myself a challenge. **Using only free data, can you build a striker shortlist that holds up under testing, and that United could actually afford?**

## Step one: who counts as a striker?

I started with every forward aged 26 or under who played 900+ league minutes in 2025/26 across Europe's top leagues: **142 players**. That's a wide net, and it includes plenty of players who aren't really strikers: wingers listed as forwards, attacking midfielders, and young players who have only had one decent season.

So I narrowed it down with two rules:

- **Enough history.** At least 1,800 minutes over the previous three seasons, so that the numbers aren't just one lucky run.
- **A real striker's profile.** At least 60% of their attacking output had to come from their own shots, rather than from setting up others.

That left **51 strikers**.

## Step two: score them

Each striker was given a score out of 100, built from five things, with the most weight on the most reliable:

| What it measures | Weight | Why |
|---|---|---|
| Quality of chances he gets (expected goals per 90) | 40% | The best long-term guide to future goals |
| Non-penalty goals per 90 in 2025/26 | 25% | Current form |
| Chances created for others (expected assists per 90) | 15% | Strikers who link play are more valuable |
| Finishing (goals minus expected goals) | 10% | Matters, but is noisy over short periods |
| Share of minutes played | 10% | Availability is an ability |

**Expected goals (xG)** gets the biggest weight for a reason. It measures how good a striker's chances are, based on where and how he shoots. Over time, it predicts future goals better than past goals do, because goals swing a lot with luck while getting into good positions is a repeatable skill.

## Step three: the real world

A ranking is just a list until you check whether the players can actually be signed. I went through every name in the top 25 by hand, checking news, contracts and transfer reports, and removed:

- Players at **elite clubs or direct rivals**, who wouldn't sell to United.
- Anyone who had **already moved in summer 2026**.
- **Players United had sold.**

That gave a realistic top 10.

![United's realistic striker shortlist, with each player's score and price range.](mufc-striker/top10.png)

| | Player | Club | Age | Score | Estimated price |
|---|---|---|---|---|---|
| 1 | Georges Mikautadze | Villarreal | 24 | 77.5 | €75m to €78m |
| 2 | Folarin Balogun | Monaco | 24 | 75.4 | €45m to €50m |
| 3 | Jonathan Burkardt | Eintracht Frankfurt | 25 | 73.4 | €29m to €33m |
| 4 | Gianluca Scamacca | Atalanta | 26 | 67.7 | €25m to €35m |
| 5 | Amine Gouiri | Marseille | 25 | 64.3 | €25m to €30m |
| 6 | Nick Woltemade | Newcastle (on loan at Juventus) | 23 | 63.9 | €55m to €65m |
| 7 | Elye Wahi | Frankfurt (on loan at Nice) | 22 | 61.1 | €10m to €12m |
| 8 | Moise Kean | Fiorentina | 25 | 58.8 | €62m |
| 9 | Valentín Castellanos | West Ham | 26 | 58.5 | €25m to €30m |
| 10 | Justin Njinmah | Werder Bremen | 24 | 57.0 | €5m to €9m |

Some of these come with useful context. Balogun's move to Everton collapsed over a medical, and Monaco were reported to be planning a January sale. Kean has a €62m release clause that's only active for two weeks in July. Njinmah's contract ends in June 2027, so he'll be cheap or free.

## Step four: does it hold up?

A ranking is only useful if small changes don't flip it. Two things in particular could change the order.

**League strength.** Scoring 15 goals in Ligue 1 isn't the same as scoring 15 in the Premier League. I rescored the list with mild and strong discounts for the weaker leagues.

**Luck.** A striker's goals and shots in any season include an element of chance. So I re-ran the whole ranking **2,000 times**, each time randomly varying every player's goals, shots and key passes by the amount you'd expect from luck alone.

![How often each player stays near the top when the data is randomly varied.](mufc-striker/stability.png)

**Mikautadze, Balogun and Burkardt stayed in the buyable top three under every league weighting**, and in the top five in 88% to 96% of the random re-runs. That's a strong result. Whatever reasonable assumption you make, these three come out on top.

Below them, it's much closer. Ranks 4 to 10 were separated by small margins, and the gaps between them were mostly noise. Gouiri, for example, drops from 5th to 8th when Ligue 1 is discounted, while Castellanos and Woltemade rise. The honest conclusion is that the top three are clearly the best options, and the next seven are a group rather than a ranking.

## What kind of striker?

The score tells you how good a striker is. It doesn't tell you whether he'd fit.

![Each candidate's profile compared with Benjamin Šeško's.](mufc-striker/radars.png)

United already have **Benjamin Šeško**, and his profile is extreme: **100th percentile for finishing but 24th for creating** among these 51 strikers. He's a pure finisher who rarely sets up others. So the type of striker United add matters. Do they want a replacement, a partner, or someone who can do both?

- **Partners who create:** Nick Woltemade and Justin Njinmah. They'd complement Šeško, linking play and setting up chances for him.
- **Both:** Mikautadze, Scamacca and Gouiri score and create, so they could play alongside Šeško or replace him.
- **Replacements:** others are similar finishers, adding depth rather than a different option.

## Value for money

The last question is price. The simplest approach, score per euro, rewards cheap players almost by default: a €5m striker will always look good value even if he's not an upgrade. So I measured value differently: **how much does it cost for each point of improvement over Šeško?** That uses the transfer fee plus four years of the player's current wages, a minimum estimate since United would probably pay more.

![Four-year cost for each point of improvement on Šeško.](mufc-striker/value.png)

**Jonathan Burkardt (€3.6m per point), Folarin Balogun (€3.7m) and Georges Mikautadze (€5.2m) were the best value.** Mikautadze is the most expensive of the three, but also the best.

Moise Kean, Valentín Castellanos and Justin Njinmah all scored below Šeško on this model. So, however cheap some of them are, they're squad options, not upgrades.

## Fitness

One more factor matters a lot for strikers: how often they play. Over four seasons, **Scamacca played under half the available minutes in every one**, and Burkardt did so in two of four. A striker who's injured for half the season isn't worth his score.

## What it means

The data points to three strikers who are good, available, affordable and robust to every test I tried: **Georges Mikautadze, Folarin Balogun and Jonathan Burkardt**. Of those, Burkardt is the best value, Mikautadze the best player, and Balogun perhaps the most realistic, given Monaco's reported willingness to sell.

What data can't judge is everything that doesn't show up in the numbers: hold-up play, pressing, physical strength, how a player handles pressure at a club like United, and how he'd fit in the dressing room. That's what video and scouting are for. The point of a shortlist like this is to make sure the scouts are watching the right players.

## Limits

- **No xG for 2025/26.** Current form is measured with goals only.
- **No La Liga history** in the Understat data, so La Liga-only forwards are on a separate watchlist rather than in the score.
- **League weights are assumptions**, not measured values.
- **Prices and wages are estimates** from press reports and salary trackers, not confirmed figures. Wages are current-club wages.
- **Not in the data:** headers, hold-up play, pressing, physical output and tactical fit.
