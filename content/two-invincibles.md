---
title: Two Invincibles: who rode their luck more, Arsenal or Leverkusen?
short: Arsenal in 2003/04 and Bayer Leverkusen in 2023/24 both went a whole league season unbeaten. Going by the chances they created and allowed, Arsenal's season was the far less likely of the two.
card: Both went a league season unbeaten. Replaying every shot shows whose record was harder to explain.
section: stories
image: two-invincibles/part1a_expected_defeats.png
thumb: thumbs/two-invincibles.jpg
data: StatsBomb open data: every league match of both seasons (38 for Arsenal, 34 for Leverkusen)
tools: Python, match simulation
links: Read it on Medium|https://medium.com/@rafiz.hridoy/two-invincibles-20-years-apart-ed41e27e7e0e
links: Code on GitHub|https://github.com/rafizrayhan/statsbomb-two-invincibles
---

Only a handful of teams have ever gone through a full top-flight league season without losing a match. Two of the most famous are 20 years apart. Arsène Wenger's Arsenal did it in the 2003/04 Premier League, the side that became known simply as "the Invincibles". Xabi Alonso's Bayer Leverkusen did it in the 2023/24 Bundesliga, ending Bayern Munich's run of 11 titles in a row along the way. Both finished on 90 points.

| | Arsenal 2003/04 | Leverkusen 2023/24 |
|---|---|---|
| Record | Won 26, drew 12, lost 0 | Won 28, drew 6, lost 0 |
| Goals | 73 scored, 26 conceded | 89 scored, 24 conceded |
| Points | 90 from 38 games | 90 from 34 games |

Unbeaten seasons are usually told as stories of brilliance, and both teams were brilliant. But I wanted to ask a harder question, one that the final table can't answer: **if you replayed every one of their matches, how often would those performances produce an unbeaten season?** And if neither "should" have done it, how did they?

## How to replay a season

To answer that, I used **expected goals (xG)**. Every shot gets a value between 0 and 1: the chance that a shot like it, from that spot and in that situation, ends up as a goal. A tap-in from two yards might be worth 0.7. A long-range effort might be worth 0.03. Add them up and you get a fair picture of the chances a team made and gave away, whatever the final score.

StatsBomb, a football data company, has released free, shot-by-shot data for every league match of both seasons, recorded from video. That let me replay every match **20,000 times**. In each replay, every shot either goes in or doesn't, with a probability equal to its xG. Some replays end the way the real match did. Others don't. Count up the results and you get each team's chance of winning, drawing and losing each game, based purely on the chances on the pitch.

## Neither team "should" have gone unbeaten

![Number of defeats in 20,000 replays of each season. Both teams went unbeaten, the bar on the far left.](two-invincibles/part1a_expected_defeats.png)

The answer was clear. On the chances they created and allowed, Arsenal's most likely season had about **7 defeats**, and Leverkusen's about **5**. Both teams were very good. But very good teams still lose a few games a season, because football is a low-scoring sport and a single shot can decide a match.

**Arsenal's chance of going unbeaten came out at about 1 in 16,000. Leverkusen's was about 1 in 340.** Both are remarkable. But Arsenal's record was much further from what their chances predicted.

I tested that result in several ways: counting rebounds as one chance rather than two, adjusting xG up and down by 10%, and adjusting it for how well each team's finishing matched its xG over the season. Arsenal's chance stayed between about 1 in 12,000 and 1 in 20,000, and Leverkusen's between 1 in 320 and 1 in 360. The conclusion doesn't depend on the details.

## The matches that could have ended it

![Every match of both seasons: the chance of a win, draw or defeat from both teams' shots, and the real result.](two-invincibles/part1b_every_match.png)

Looking match by match shows where each run nearly ended.

Arsenal's closest call came in September 2003 at Old Trafford. The match finished 0-0, but on the chances, **Arsenal had a 72% chance of losing it.** That was the day Ruud van Nistelrooy hit the bar with a stoppage-time penalty. A month later, a 1-1 draw away at Charlton was almost as narrow an escape: a 67% chance of defeat on the chances.

Leverkusen's most dangerous afternoon was away at Stuttgart in December 2023. It finished 1-1, but they had a **59% chance of losing** on the chances. They also beat RB Leipzig 3-2 on the opening weekend in a game the chances said they would lose 42% of the time.

Every unbeaten season needs a few of these escapes. Arsenal needed more of them, and bigger ones.

## Leverkusen won late. Arsenal let points slip late.

The biggest difference between the two teams came in the final minutes of matches.

![Goals from the 85th minute on, and the points they won or cost each team.](two-invincibles/part2_late_goals.png)

Leverkusen became famous for late goals, and the data shows why. They scored **11 non-penalty goals from the 85th minute on**, from chances worth only 7.2 xG. Those late goals were worth **9 extra points** compared with where they stood at the 85th minute. With average finishing, scoring that many late goals from those chances would happen only about 1 time in 13.

Arsenal were the opposite. Their late goals matched their late chances, and late equalisers against them **cost them 6 points**. Where Arsenal stood out was in recovering from bad positions over the whole match. They went behind in 9 games and still took 21 of the 27 points available in them. Leverkusen went behind in 7 games and took 11 of 21.

So both teams escaped, but in different ways. Leverkusen escaped at the very end. Arsenal escaped throughout.

## Two very different ways to be unbeaten

The two teams didn't play the same way at all.

![How each team played with and without the ball, and how their goals came.](two-invincibles/part3_two_styles.png)

**Arsenal were a counter-attacking team.** They moved the ball from their own half to the final third faster, played twice as many long balls, and scored **20 goals, 27% of their total, within 15 seconds of winning the ball**. Picture Henry, Pirès and Ljungberg breaking at speed, and that's exactly what the numbers show.

**Leverkusen were a possession team.** They averaged **8.1 passes per possession against Arsenal's 4.6**, and more than half of their possessions had five passes or more. They defended about 11 yards higher up the pitch, got into the opponent's box about 20 times a match against Arsenal's 13, and scored **16 goals from corners and free kicks, twice as many as Arsenal**.

Defensively, the two were almost identical. Opponents created about 0.7 to 0.8 expected goals per match against both. Whatever else separated them, both teams were very hard to create chances against.

## One superstar against a shared load

![Each player's goals and assists as a share of the team's league goals.](two-invincibles/part4_players.png)

Arsenal ran through **Thierry Henry**. He scored 30 league goals and set up 6 more, so he was directly involved in **36 of their 73 goals, 49%**, and scored 41% of them himself. Robert Pirès was a strong second, with 14 goals and 6 assists. After that, the contributions drop off sharply.

Leverkusen spread the load. **Six players scored 5 goals or more**, and no one was involved in more than 26% of the team's goals. The busiest contributors were:

- **Alejandro Grimaldo**, a left wing-back, with 10 goals and 13 assists.
- **Victor Boniface**, the top scorer, with 14 goals, only 16% of the team's total.
- **Florian Wirtz**, with 11 goals and 10 assists.
- **Jeremie Frimpong**, a right wing-back, with 9 goals and 7 assists.

That two of Leverkusen's four biggest goal threats were wing-backs says a lot about how Alonso's team played: everyone attacked.

## What it means

Both seasons were extraordinary, but in different ways.

Leverkusen's record leaned on late goals. They kept winning, or rescuing, games in the last five minutes, more often than their chances suggested they would. You could call that luck, or you could call it a squad deep enough that the substitutes were still dangerous at the end of matches.

Arsenal's record leaned on not losing games their chances said they could have lost, with a forward line built around one great player. On the numbers, they were the less likely of the two unbeaten seasons, by a long way.

If you're asking who rode their luck more, the data points to Arsenal. If you're asking who found more ways to win, it points to Leverkusen. Neither answer takes anything away from what either team achieved. It just shows how thin the line is between an unbeaten season and a very good one.

## Limits

- **The score changes how teams play.** The replays treat every shot as if the score didn't matter, but teams that are winning often sit back and allow late chances. Both teams led for about half of all minutes, so this method probably underrates them a little.
- **Two teams, not two eras.** The free data only includes these two teams' matches, not the rest of either league, so every comparison is between Arsenal and Leverkusen, not between football in 2004 and 2024.
- **Different eras, different habits.** I left out a common pressing measure because it counts fouls and tackles, and there were far more of both in 2003/04. Using it would partly measure refereeing, not pressing.
- **xG is one model.** Both seasons were recorded later from video by StatsBomb, so small details may be logged differently from live data.
