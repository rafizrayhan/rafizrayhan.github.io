---
title: Winger, false nine, playmaker: how did Messi keep reinventing himself?
short: Across 16 seasons at Barcelona, Lionel Messi played at least five different roles, then a sixth to win the 2022 World Cup. The one thing that never changed was his finishing.
card: Sixteen seasons, five Barcelona roles and a sixth for the World Cup. One thing never changed.
section: stories
image: messi/part1a_heatmaps_by_season.png
thumb: thumbs/messi.jpg
data: StatsBomb open data: Messi's La Liga matches 2004/05 to 2020/21 (519 appearances), plus his 7 matches at the 2022 World Cup
tools: Python, match simulation
links: Read it on Medium|https://medium.com/@rafiz.hridoy/winger-false-nine-playmaker-how-did-messi-keep-reinventing-himself-35e5466da4bf
links: Code on GitHub|https://github.com/rafizrayhan/statsbomb-messi-evolution
---

Many great players find one role and stay in it for their whole career. A goalscoring centre-forward stays a goalscoring centre-forward; a playmaker stays a playmaker. Lionel Messi kept changing his.

He arrived in Barcelona's first team as a teenage right winger. Under Pep Guardiola he became a false nine, a centre-forward who dropped into midfield. Later he drifted back to the right, and in his final years he played wherever the ball was, as much a midfielder as a forward. Then, at 35, he won the World Cup playing a role unlike any of those.

StatsBomb, a football data company, has released free, event-by-event data for almost every league match Messi played for Barcelona: **519 appearances and more than 43,000 minutes over 16 seasons**, plus his seven matches at the 2022 World Cup. Every pass, touch, dribble and shot is recorded with its location. That makes it possible to follow his career season by season and ask two questions: **how did his game change, and did he stay elite every time it did?**

## Five Messis at Barcelona

Where a player touches the ball tells you what job he is doing. A winger's touches hug the touchline. A striker's cluster around the penalty area. A playmaker's spread across midfield. Messi's touches split his Barcelona career into five clear phases.

![Where Messi touched the ball, season by season. Darker blue means more touches. Barcelona attack left to right, so the right wing is the bottom edge.](messi/part1a_heatmaps_by_season.png)

1. **The right winger (2005/06 to 2008/09).** As a young player, 55% to 66% of his touches were in the right-hand third of the pitch. This is the Messi who cut inside onto his left foot from the touchline.
2. **A season of change (2009/10).** Guardiola began to move him inside. His touches spread across the right and the centre.
3. **The false nine (2010/11 to 2013/14).** He moved into the middle, with up to 56% of his touches in the central third, and became the centre of the attack. Defenders didn't know whether to follow him into midfield or hold their position.
4. **Back on the right (2014/15 to 2016/17).** With Luis Suárez arriving to play through the middle, he moved back to the right side, alongside Suárez and Neymar.
5. **The free role (2017/18 to 2020/21).** He dropped deeper and went wherever the ball was, with 14% to 17% of his touches in his own half.

These phase boundaries are approximate. His role changed gradually, not overnight. But the overall pattern is unmistakable: Messi played at least four different positions at the highest level.

## The finishing never changed

Through all five roles, one thing stayed the same: he scored more than his chances deserved.

**Expected goals (xG)** measures the quality of a chance. It's the share of shots like it, from that spot and in that situation, that end up as goals. A tap-in might be worth 0.7; a shot from 25 yards might be worth 0.04. Most players, even very good ones, score roughly what their xG says over a long career. Messi didn't.

He scored **411 non-penalty league goals from chances worth 265 expected goals**, 146 more than an average finisher would have scored from the same chances. He beat his xG in **15 of his 16 seasons**. The only exception was 2007/08, an injury-hit season when he was 20.

![Messi's goals against expected goals, season by season.](messi/part2a_goals_vs_xg.png)

His most extraordinary season was 2012/13: **42 non-penalty goals from chances worth about 19 xG**. He scored more than twice what the chances suggested.

## Could it be luck?

Over one season, a player can beat his xG by luck. Over 16, that becomes much harder. To test it, I replayed every one of his 2,272 non-penalty shots 20,000 times, as if an average finisher had taken them. In each replay, every shot goes in with a probability equal to its xG.

![How many goals an average finisher scores from Messi's chances, across 20,000 replays of his career.](messi/part2b_simulation.png)

The average finisher scored about 265 goals. **The best of all 20,000 replays reached 323. None came close to 411.** Only 4 of the 20,000 replays beat xG in 15 or more seasons, as Messi did.

There's a fair objection. Maybe StatsBomb's xG is simply too low for everyone, and Messi only looks special because of that. To check, I looked at every shot in the one full La Liga season in the data, 2015/16. All players together scored only 5% more than xG. Even if you boost Messi's xG by 5%, the average finisher reaches 278 goals, and still no replay gets near 411. In that same 2015/16 season, Messi's finishing ranked **3rd of 65** La Liga players with 40 or more shots, and that was far from his best year.

That gap is skill, not luck.

## How his goals changed

![Where Messi's shots came from in each phase of his career.](messi/part2c_shot_maps.png)

The way he scored changed with his role. As a false nine, **66% of his shots came from inside the box**. In his free role, only 47% did. He took more shots from distance, and he became one of the best free-kick takers in the world: **20 of his 111 goals in the free-role years came directly from free kicks**. A player who once scored mainly by running through defences was now scoring from 25 yards out.

## Gradually more of a playmaker

As he got older, more of Messi's value came from setting up others.

![How much of Messi's attacking output came from creating chances for teammates, season by season.](messi/part3_the_creator.png)

To measure this, I compared the quality of the chances he created for teammates (**expected assists, or xA**) with the quality of the chances he took himself. As a false nine, creating made up 18% to 29% of his attacking output. From 2015/16 to 2019/20 it was 37% to 45%. (His early winger seasons also show high shares, but that was because he shot less, not because he created more.)

Other numbers tell the same story. His passes into the penalty area rose from 1 or 2 per 90 minutes as a young winger to about 4 or 5. His expected assists peaked between 0.32 and 0.37 per 90 minutes in those years. Across his Barcelona career, he set up **186 league goals** from passes worth 142 expected assists. That gap mostly reflects his teammates' finishing, especially Suárez's, rather than anything about Messi's passing.

## Fewer dribbles, but still carrying the ball forward

Messi's dribbling defined his early career. You might expect it to fade completely with age. It didn't, quite.

![Messi's take-ons and ball carrying, season by season.](messi/part4_the_dribbler.png)

He took players on less often as he aged: **about 10 take-ons per 90 minutes at his peak, about 7 in his last four seasons**. Measured per touch, the drop was even bigger, from about 6 take-ons per 100 touches to under 3.

But he didn't stop driving forward with the ball. The distance he carried it towards goal **didn't fall at all: 254 yards per 90 minutes at his peak, 256 late on**. His carries into the box fell only a little, from 2.7 to 2.2 per 90. He picked his moments instead of trying to beat everyone, carrying the ball into space rather than into defenders.

## A sixth Messi won the World Cup

In Qatar in 2022, Messi was 35 and playing for Argentina, not Barcelona. Which version of him won the World Cup?

![Messi at the 2022 World Cup compared with each of his Barcelona phases.](messi/part5_world_cup_2022.png)

The answer is: none of them. It was a new one.

- He played **deeper than in any Barcelona phase**, with 23% of his touches in his own half, against 11% to 16% at Barcelona.
- He took players on less: **4.4 times per 90 minutes**, against 7.3 to 10.6 at Barcelona.
- He had his lowest shooting threat, with chances worth 0.26 non-penalty xG per 90.
- **51% of his attacking output came from creating**, more than in any Barcelona phase.

He still scored 7 goals (4 of them penalties) and set up 3, and Argentina won the tournament. He wasn't the player who ran past five defenders anymore. He was the player who found the pass that decided the game, with teammates doing the running around him.

## What it means

Messi's career is a lesson in adapting. As his legs, his coaches and his teammates changed, he changed what he did, from winger to striker to playmaker and finally to something like a deep-lying conductor. Each time, he found a way to stay among the most effective players on the pitch.

What stayed constant was the part that's hardest to coach: turning chances into goals far more often than anyone else would. Positions, roles and tactics changed around him for 16 years. The finishing never did.

## Limits

- **The data is built around Messi.** It includes almost exactly the matches he played, not every Barcelona match, so it suits a study of him but not of the team.
- **Older seasons were recorded later from video.** The project assumes StatsBomb logged events in the same way across all 16 seasons. The early take-on numbers are where this matters most.
- **xG doesn't see everything**, such as exactly where defenders stood before StatsBomb started recording that. Part of his overperformance could be chance quality that xG misses. The 2015/16 check rules out the simplest version of this.
- **Age, coaches and teammates all changed together**, so this shows how his game changed, not why.
- **The World Cup is a different test**: seven matches, a different team and a different competition. It compares roles, not quality.
