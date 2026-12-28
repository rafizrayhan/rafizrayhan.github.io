---
title: The Premier League tax
short: How much more do English clubs pay for the same player? Across 4,888 transfers since 2013, a Premier League buyer pays about 1.8 times what a club in Serie A, La Liga, the Bundesliga or Ligue 1 pays for the same profile.
card: 4,888 transfers show how much more English clubs pay for the same player, and where the same numbers come cheapest.
section: recruitment
image: pl-tax/same_player.png
data: 4,888 paid transfers from 2013/14 to 2025/26, with each player's league record in the 12 months before the move (Transfermarkt data)
tools: Python, regression with season effects, clustered standard errors
links: Code on GitHub|https://github.com/rafizrayhan/premier-league-transfer-tax
---

Every summer, someone in football says it: the moment a Premier League club calls, the price goes up. Selling clubs know English teams have the biggest television deals in the world, so they ask for more. Fans call it the Premier League tax.

It sounds right. But it is also hard to prove, because Premier League clubs tend to buy better players. If they pay more, is it because they are charged more, or because they are buying more?

To separate the two, I compared Premier League buyers with clubs in Serie A, La Liga, the Bundesliga and Ligue 1 buying players with the same profile.

## The data

The data comes from a free dataset built from Transfermarkt. It covers transfer fees, player details and 1.9 million individual match appearances.

I kept every paid transfer of at least €500,000 from summer 2013 onwards where the player's last 12 months are known. That means the selling club had to play in one of the 14 European leagues with match data, such as England, Spain, Germany, Italy, France, Portugal and the Netherlands. The buying club could be anywhere.

I also removed anything that would give a misleading picture of a player's recent form. That included moves where the data for the selling club's season is badly incomplete, players who had arrived from an untracked league less than a year before, and players with no league minutes at all, which almost always meant they were on loan somewhere the data does not cover.

That left **4,888 transfers**, of which **822 were made by Premier League clubs**.

For each transfer, I recorded what a scout would look at first:
- the player's age and position
- league minutes, goals and assists in the 12 months before the move
- minutes in the Champions League and Europa League
- the league he actually played in, which differs from the selling club for players coming back from loan
- the season, because fees have risen over time

Then a regression model compared fees between buying leagues, holding all of those things equal.

## The answer: about 1.8 times as much

![The same player, priced for five different buyers. A Premier League club is expected to pay €17.6m; clubs in the other four big leagues between €9.1m and €10.3m.](pl-tax/same_player.png)

For the same player, a Premier League club pays **about 1.8 times** what a club in the other big four leagues pays. The 95% range is 1.5 to 2.1 times, so the premium is clearly real.

Against each league separately, the Premier League pays 1.7 times what Serie A clubs pay, 1.7 times Ligue 1, 1.9 times La Liga and 1.9 times the Bundesliga.

To make that concrete, take a 23-year-old forward from Ligue 1 who played 2,500 league minutes last season, scoring 8 goals and setting up 4. In summer 2025, the model expects a Serie A club to pay about **€10.3m** for him, a Ligue 1 club €10.1m, a La Liga club €9.5m and a Bundesliga club €9.1m. A Premier League club is expected to pay **€17.6m**.

## Is it just better players?

The obvious objection is that numbers don't capture everything. Premier League clubs have the biggest scouting departments in the world. Maybe they spot players who are better than their goals and minutes suggest, and pay for that.

To test this, I added Transfermarkt's own valuation of each player at the time of the move. Those valuations are set by Transfermarkt's community of contributors who follow the players closely, and they capture things the numbers miss, such as reputation, potential and contract situation.

![The typical Premier League fee is 125% of the player's Transfermarkt value. Serie A and Ligue 1 pay about 100%, the Bundesliga 94% and La Liga 90%.](pl-tax/fee_vs_value.png)

The simple version first. Across these transfers, the typical Premier League fee is **125% of the player's market value**. Serie A and Ligue 1 clubs typically pay almost exactly the market value. Bundesliga clubs pay 94% and La Liga clubs 90%.

In the model, holding both the player's numbers and his market value fixed, the Premier League premium shrinks from 1.8 times to **about 1.4 times**. Some of the gap was English clubs buying better players. But a large part remains. For the same player, with the same valuation, English clubs still pay around 40% more.

## Shopping abroad costs the most

The premium isn't the same everywhere.

When Premier League clubs buy from each other, they pay about **1.3 times** what clubs in the other big leagues pay for the same player. When they buy from abroad, it rises to about **1.9 times**.

That fits the story selling clubs tell. A Dutch, Portuguese or German club negotiating with an English buyer knows exactly how much money is on the other side of the table. Between Premier League clubs, everyone knows everyone else's budget, and the premium is smaller.

## Has it got worse?

![The Premier League premium by period: 1.7x in 2013-16, 1.6x in 2017-19, 2.0x in 2020-22 and 1.9x in 2023-25.](pl-tax/over_time.png)

You might expect the tax to have grown as Premier League television money has. The estimates do edge up, from about 1.6 to 1.7 times before 2020 to 1.9 to 2.0 times since. But the ranges overlap heavily. The fair conclusion is that the premium has been large throughout, somewhere between 1.6 and 2 times, with no clear trend.

## Where the same numbers come cheapest

The same model also shows how differently the market values the same output depending on where it happened.

![The cost of the same goals and minutes by league, with the Premier League at 100: Serie A 56, La Liga 53, Bundesliga 45, Ligue 1 44, Portugal 28, Netherlands 21.](pl-tax/where_to_shop.png)

If a player with a given set of numbers costs 100 when those numbers came in the Premier League, the same numbers cost about 56 from Serie A, 53 from La Liga and around 45 from the Bundesliga or Ligue 1. From Portugal, it is 28. From the Netherlands, it is 21.

This needs care. A goal in the Eredivisie is not worth a goal in the Premier League, and the market knows it. This chart doesn't say those players are bargains. It shows how much discount each league's numbers carry. For a recruitment department, that is the real question: is the discount bigger than the drop in level? Clubs like Brighton and Brentford are known for answering it well.

## What this can't tell you

The data has real limits, and they matter.

- **Contracts.** A player with one year left costs far less than the same player with four. The data only has each player's current contract, not the one at the time of the move.
- **Fee structures.** Add-ons, sell-on clauses and loans with an obligation to buy are recorded as a single fee.
- **Coverage.** Recent form is only known for the 14 leagues with match data.
- **Unseen quality.** Even after adding market values, Premier League clubs may still be buying something the data can't see.

None of these is likely to explain a premium of 40% or more on its own, but they are why the figures are estimates, not exact prices.

## What it means

The Premier League tax is real. For the same player, English clubs pay roughly 1.8 times what their rivals in Italy, Spain, Germany and France pay, and around 1.4 times even when the player's market value is the same. It is steepest when they shop abroad, and it has stayed large for more than a decade.

For selling clubs, that is simply good business. For English clubs, it is part of the price of being the richest league in the world. And for everyone else, it is a reminder that a transfer fee says as much about the buyer as about the player.
