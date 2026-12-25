---
title: How do you find players who play like the one you want?
short: A free scouting tool for the Big 5 European leagues. It groups 1,458 players by how they actually play, not by the position on the team sheet, then helps you build a shortlist and find similar players.
card: 1,458 players grouped by how they actually play, with a shortlist builder and a similar-player search.
section: recruitment
image: big5/map.jpg
thumb: thumbs/big5-scouting-tool.jpg
data: FBref season statistics for the Big 5 leagues, 2024/25 (via Kaggle): every outfield player with 900+ league minutes
tools: Python, HTML, CSS, JavaScript
links: Open the tool|https://rafizrayhan.github.io/big5-scouting-tool/
links: Code on GitHub|https://github.com/rafizrayhan/big5-scouting-tool
---

When a club loses a key player, the first question in the recruitment meeting isn't "who's the best defender available?" It's "who can do what he did?"

That sounds simple, but positions hide a lot. Two players listed as defenders can have completely different jobs. One spends the game heading the ball away from his own box. The other spends it overlapping down the wing and whipping in crosses. Sign the wrong one and you've bought a good player who doesn't fit.

The clubs that recruit best, the Brightons and Brentfords of this world, start from what players actually do on the pitch, and only then look at the name, the price and the video. I wanted to build a tool that works the same way, using free data, and that anyone could open in a browser.

It covers **every outfield player with 900+ league minutes in the Premier League, La Liga, Serie A, the Bundesliga and Ligue 1 in 2024/25: 1,458 players**, from 96 clubs.

## Describing a player with numbers

Each player is described by 26 measures, mostly per 90 minutes so that regular starters and rotation players can be compared fairly. They cover six areas of the game:

- **Shooting:** how many shots, how good the chances are, how often he gets into the box.
- **Creating:** passes that lead to shots, expected assists, passes and crosses into the box.
- **Moving the ball forward:** progressive passes and carries, and how often he receives the ball in advanced positions.
- **Keeping the ball:** pass completion, touches, dribbles won and how often he loses it.
- **Defending:** tackles, interceptions, blocks, recoveries and clearances.
- **In the air:** headers won and how often he wins them.

Put those 26 numbers side by side and you have a fingerprint of how someone plays.

## A map of playing styles

Fingerprints with 26 parts are hard to compare by eye, so the tool does two things. First, it boils the 26 measures down into a smaller number of underlying patterns, such as "does a lot in the opponent's box" or "does a lot of defending". Second, it groups together players whose patterns look alike. That gives each player a role, and places him on a map where players who play in a similar way sit close together.

I fixed the rules for this before looking at any results, so the data, not me, decided how many roles there should be. In each of the three position groups, the answer came out the same: three roles, nine in all.

![The role map for defenders. Each dot is a player; players close together play in a similar way.](big5/map.jpg)

| Defenders | Midfielders | Forwards |
|---|---|---|
| Centre-back | Ball-winning midfielder | Central striker |
| Full-back | Attacking midfielder | Hard-working wide forward |
| Attacking full-back | Playmaker | Creative forward |

The groups make sense to anyone who watches football:

- **Ball-winning midfielders** include Moisés Caicedo, Ryan Gravenberch and Marten de Roon.
- **Playmakers** include Bruno Fernandes, Bruno Guimarães, Federico Valverde and Granit Xhaka.
- **Creative forwards** include Mohamed Salah, Kylian Mbappé, Lamine Yamal and Raphinha: forwards who create as much as they finish.
- **Hard-working wide forwards** include Bryan Mbeumo, Jarrod Bowen and Morgan Rogers.
- **Central strikers** include Chris Wood, Romelu Lukaku and Yoane Wissa.

Sometimes the groups say something the team sheet doesn't. Alessandro Bastoni plays centre-back in Inter's back three. But he's in the 97th percentile of defenders for crosses and the 88th for progressive carries, so the data puts him with the full-backs. Anyone who has watched Inter knows that's exactly how he plays: he steps out of the back line and joins the attack. A club that wanted "the next Bastoni" shouldn't be looking only at centre-backs.

Joško Gvardiol, listed as a defender, ends up as an attacking full-back for the same reason. The data doesn't care what the team sheet says; it cares what the player does.

## Build a shortlist like a recruitment brief

The shortlist page works like a brief from a head coach or sporting director. Pick a position and a role, set an age limit and a minimum number of minutes, and the tool lists everyone who is in the top half of their position for that role's strongest areas. You can also pick which leagues, clubs and nationalities to include.

![The shortlist page: young midfielders, judged on their own role's strengths.](big5/shortlist.jpg)

Here's an example. Ask for midfielders aged 24 or under with 900+ minutes, and you get 115 players. Narrow it to playmakers and it's 27, ranked by how well they score on the things playmakers are judged on: passes into the final third, progressive passes and touches. You can add your own measures to the brief, such as "at least the 70th percentile for tackles", and the list updates straight away.

The important detail is that every player is judged against his own role's brief. A ball-winning midfielder isn't marked down for not playing killer passes, and a playmaker isn't marked down for not making tackles. That's how a real recruitment department thinks.

## Every player's profile

![A player profile. Each bar is a percentile against all players in the same position group.](big5/profile.jpg)

Click any name and you get his profile. Every number is a percentile against players in the same position across all five leagues. A percentile of 80 means he's ahead of 80% of them. Long bars show what he's good at; short bars show what he isn't. The raw per-90 numbers sit alongside, together with his set-piece duties.

## Finding similar players

![The similar-player search, with filters for age, league and role.](big5/similar.jpg)

Pick a player and the tool lists the ten players whose numbers look most like his. You can filter the results by age, league or role, and compare any two players side by side.

This is often the most useful part for a club. If you like a player but can't afford him, the next question is: is there a younger or cheaper version somewhere else? A search like this can scan five leagues in seconds and suggest names to watch.

## Does it actually work?

It's easy to build a similarity search. It's harder to show it finds the right players. Players who changed club in the middle of the season gave me a fair test. I treated each spell at each club as if it were a different player, and checked whether the tool would find the same player's other spell.

For 32 players and 64 searches:

| The same player's other spell ranked | How often | By pure chance |
|---|---|---|
| 1st | 6% | 0.2% |
| Top 5 | 14% | 1% |
| Top 10 | 22% | 2% |

That's about ten times better than chance. But it also shows the limits honestly. A new club often means a new role, new teammates and a different style, and a short spell can move a player a long way. **It's a tool for building a watch list, not for making the final decision.**

## Checking the numbers

A recruitment tool is only useful if its numbers are right. Before the site went live, I checked that every club's minutes added up to the number of games they played, that the Premier League goals matched the official season total of 1,115, and that every one of the 1,458 profiles on the website matched an independent calculation. Running the whole process again from the raw data gives exactly the same result.

## What it means

Data can't replace watching a player. It doesn't know if he's a good teammate, how he handles pressure or whether he'll settle in a new country. What it can do is search all five leagues in seconds and make sure the right players get watched. That's the job this tool is built for: the first filter in recruitment, not the last.

## Limits

- **One season and five leagues.** The next version will add more leagues, more seasons and radar charts.
- **Event stats only.** It can't see pressing, off-the-ball movement, injuries, wages or contracts.
- **No adjustment for team or league.** A midfielder in a dominant team gets more of the ball, and five tackles per 90 count the same in every league.
- **Ages are approximate.** They're worked out from birth year only, so they can be a year out.
