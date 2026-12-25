---
title: Does age matter in football?
short: In Europe's top five leagues in 2025/26, most minutes went to players aged 23 to 29, and goalkeepers peaked eight years later than everyone else. But attackers who got to play scored at much the same rate at every age.
card: Who plays at each age, and why attackers seem to score at the same rate whatever their age.
section: stories
image: age/part1.png
data: FBref 2025/26 season data for the Premier League, La Liga, Serie A, Bundesliga and Ligue 1 (via Kaggle): every league minute played
tools: Python
links: Code on GitHub|https://github.com/rafizrayhan/football-age-profile-2025-26
---

Football has strong ideas about age. Strikers peak at 27. Teenagers aren't ready for the first team. Players over 30 are past it. Goalkeepers get better with age. Clubs build transfer policies around these beliefs: some won't offer long contracts to anyone over 30, others pay huge fees for teenagers in the hope that they'll grow into stars.

But how much of that is true? I took **every league minute played in Europe's top five leagues in 2025/26** (the Premier League, La Liga, Serie A, the Bundesliga and Ligue 1) by **2,688 players at 96 clubs**, and asked three questions:

1. **Who gets the minutes** at each age?
2. **Do attackers score more** at a certain age?
3. **Who are the teenagers and veterans** who broke through?

## Who gets the minutes

![Share of all league minutes played at each age, by position.](age/part1.png)

The first answer is clear. Football belongs to players in their mid-twenties.

- **Players aged 23 to 29 played 58% of all league minutes.** Players aged 22 and under played 22%, and those 30 and over 20%.
- **The single age with the most minutes was 25**, with 10% of all minutes. The average minute in Europe's top five leagues was played by a 25.9-year-old.
- **Teenagers played just 4.6% of all minutes**, and players aged 33 or over 6.6%.

## Goalkeepers peak eight years later

The biggest difference was between positions. Minutes peak at **24 for midfielders and forwards**, **26 for defenders**, and **32 for goalkeepers**.

That's a huge gap. **43% of all goalkeeping minutes went to keepers aged 30 or over**, against just 16% for midfielders and forwards.

It fits the old idea that goalkeepers improve with age. A goalkeeper's job relies less on speed and stamina, which decline from the late twenties, and more on positioning, decision-making and reading the game, which improve with experience. A 32-year-old midfielder might be losing a yard of pace. A 32-year-old goalkeeper is often at his best.

## Different leagues, different ages

The five leagues treat age very differently.

| League | Minutes to players aged 21 or under | Average age |
|---|---|---|
| Ligue 1 | 22% | 25.2 |
| La Liga | 11% | 26.6 |

**Ligue 1 is the youngest league by a distance.** It gave twice as large a share of its minutes to young players as La Liga did, and teenagers alone played 8.9% of its minutes, against just 2.5% in Serie A. That reflects how French football works: many Ligue 1 clubs develop young players and sell them to richer leagues.

**La Liga is the oldest**, giving 26% of its minutes to players aged 30 and over.

At club level, **Strasbourg were the youngest team in the five leagues, with an average age of just 21.0**, followed by **PSG at 23.1**, a striking number for the reigning European champions. **Rayo Vallecano were the oldest, at 28.4.**

## Do attackers score more at a certain age?

![Non-penalty goals per 90 minutes for attackers in each age group.](age/part2.png)

Next, the question that matters most to fans: do strikers really peak at 27?

I took the **389 attackers with 900+ league minutes** and compared how often each age group scored, leaving out penalties.

| Age group | Non-penalty goals per 90 minutes |
|---|---|
| 19 to 22 | 0.27 |
| 23 to 26 | 0.27 |
| 27 to 30 | 0.28 |
| 31 and over | 0.32 |

At first glance, the answer is no. **Every age group scored at a similar rate**, and the over-31s scored slightly more than anyone. The ranges overlap, so none of the groups is clearly better than the others.

## Why: only the good ones play

That doesn't mean age doesn't matter. It means we're only looking at the players who made it.

**Only 17% of attackers aged 19 or under reached 900 minutes, against 79% of 23-year-olds.** At both ends of the age range, a player has to be very good to get into a top-five-league team. The teenagers and veterans who do get regular minutes are the exceptional ones, already scoring at a top-five-league rate.

This is called **survivor bias**: we only see the survivors. The 33-year-old striker who still plays every week is still playing because he's still good. The many 33-year-olds who declined have already dropped out of the top leagues, so they never appear in the data. The same is true of the many talented teenagers who weren't quite ready.

So the right conclusion isn't "age doesn't affect scoring". It's that **age decides who gets the chance to play**, and once a player is good enough to play, his age says little about how often he'll score.

## The exceptions

![The teenagers and veterans who stood out in 2025/26.](age/part3.png)

Some players broke the rules at both ends.

**The teenagers:**

- **Lamine Yamal**, at 18, led all teenagers with **16 goals and 11 assists**, more than a goal or assist per 90 minutes. He's not just a good young player; he's one of the most productive attackers in Europe at any age.
- **Yan Diomandé** (18) had 20 goal contributions, and **Said El Mala** (18) 17.

**The veterans:**

- **Andrej Kramarić**, at 34, led the over-33s with **20 goal contributions** for Hoffenheim.
- **Robert Lewandowski**, at 36, scored **0.70 non-penalty goals per 90 minutes**: more than any player aged 20 or under with 1,500+ minutes.
- **Virgil van Dijk**, at 34, **played every minute** of Liverpool's league season.

## What it means

Age decides who gets the chance to play far more than how well players perform once they do. Clubs trust players in their mid-twenties, and the young and old have to be exceptional to break through.

For clubs, that has a practical lesson. A good 31-year-old striker isn't necessarily a declining asset. If he's still getting minutes in a top league, he's probably still scoring at the same rate as anyone else. And for young players, the barrier isn't usually their ability once they play. It's getting the minutes in the first place. The leagues that give young players those minutes, like Ligue 1, are often where the next stars first emerge.

## Limits

- **One season.** This is a snapshot of 2025/26, not players followed over their careers. It shows who plays at each age now, not how players develop.
- **Survivor bias** shapes every comparison of performance by age.
- **Basic stats only.** League matches only, with no expected goals or tracking data.
- **Broad positions.** Some wide attackers, like Mohamed Salah, are listed as midfielders in the data, so they aren't in the attacker group.
- **Ages are whole years** at the start of the season, so a player listed as 25 played most of the season at 25 or 26.
