---
title: Did Spain change how they play to win Euro 2024?
short: Yes, but not in the way people think. Spain had less of the ball than at their previous two tournaments, their wingers became the main weapon, and they scored far more quickly after winning the ball back. They were never a counter-attacking team.
card: Less of the ball, wingers who ran at defenders, and goals much sooner after winning it back.
section: analysis
image: spain-euro-2024/part2.png
data: StatsBomb open data: Spain's 17 matches at Euro 2020, World Cup 2022 and Euro 2024, plus every team at Euro 2024 for comparison
tools: Python
links: Read it on Medium|https://medium.com/@rafiz.hridoy/the-passing-machine-that-learned-to-run-f37407ce1ad7
links: Code on GitHub|https://github.com/rafizrayhan/statsbomb-spain-euro-2024
---

For more than a decade, Spain were the team that kept the ball. The style that won them Euro 2008, the 2010 World Cup and Euro 2012 became an identity: short passes, endless possession, opponents chasing shadows. Even after the trophies stopped coming, the style stayed.

At Euro 2020 and the 2022 World Cup, Spain had around three quarters of possession in their matches. They passed and passed and passed. And they went out on penalties both times: to Italy in the Euro 2020 semi-final, and to Morocco in the round of 16 in Qatar, where they had more than 1,000 passes and failed to score in 120 minutes. "Tiki-taka" had started to sound like an insult.

Then, under Luis de la Fuente, who took over after the 2022 World Cup, Spain went to Euro 2024 and won all seven matches and the trophy. They beat Croatia, Italy, Germany, France and England along the way.

So the question is simple: **did Spain change how they play, or did the same style just work this time?**

StatsBomb, a football data company, has released free event data for every match of all three tournaments. That made it possible to compare Spain with themselves across Euro 2020, the 2022 World Cup and Euro 2024, and with every other team at each tournament.

## How I kept the comparison fair

Comparing teams across tournaments is tricky, so I set a few ground rules first:

- **First 90 minutes only.** Extra time is played at a different pace, and penalty shootouts would add extra "shots" that aren't really shots.
- **11 against 11 only.** If someone was sent off, the match is cut at that moment, because a team with an extra player naturally has more of the ball.
- **Check for the score.** Teams that are winning often let the opponent have the ball. So I checked every finding when the score was level too.
- **Check for the opponent.** Having 60% of the ball against Germany is different from 60% against Albania. So I also compared Spain with what other teams managed against the same opponents.

## Dominant, but not alone

![Spain's rank among the 24 teams at Euro 2024 on seven measures of dominance.](spain-euro-2024/part1.png)

First, how dominant were Spain at Euro 2024? I ranked all 24 teams on seven measures. Spain were in the **top four on all seven**:

- 1st for shots
- 2nd for possession, for pressing, and for winning the ball high up the pitch
- 3rd for territory (how much of the play was in the opponent's half) and for **expected goals (xG)**, the quality of the chances a team creates
- 4th for chances conceded

Only Portugal matched that, and they went out in the quarter-finals. Being the most dominant team doesn't guarantee a trophy. But Spain added something else: they were clinical. In the first 90 minutes of their matches, they scored **13 goals from chances worth 9.9 xG**, and conceded only 3 from chances worth 5.3.

## Less of the ball

![Spain's style at three tournaments: possession, passes per possession, speed and long balls.](spain-euro-2024/part2.png)

Here's the first big change. **Spain's possession fell from 73% at Euro 2020 and 74% at the 2022 World Cup to 60% at Euro 2024.**

You might think that's just because Spain were often winning at Euro 2024 and could let the opponent have the ball. But the drop holds when the score was level: from 76% and 72% to 65%. And it holds against the same opponents: compared with what other teams managed against the teams Spain played, Spain's edge shrank from **+25 and +22 percentage points to +12**.

They also used fewer passes in each spell on the ball: about 7 per possession at Euro 2024, down from about 9 and 11. They moved the ball forward faster.

But here's what they didn't do: they didn't start hitting long balls. The share of long passes stayed almost exactly the same at all three tournaments (12%, 10%, 12%). And their build-up speed still ranked only **19th of 24** teams at Euro 2024. So they were quicker than their old selves, but they weren't a counter-attacking side. They were a possession team that had stopped passing for the sake of it.

## Same flanks, different wingers

![Where Spain's attacks went, and what their wingers did, at each tournament.](spain-euro-2024/part3.png)

The second change was on the wings, and it was about people more than plans.

Spain's attacks reached the final third down each side in almost exactly the same proportions at all three tournaments. Left, centre and right barely moved. What changed was what happened once the ball got out wide.

At Euro 2024, Spain had **Lamine Yamal**, who turned 17 during the tournament, on the right, and **Nico Williams** on the left. Between them they played 79% of Spain's winger minutes, and they did something Spain's previous wingers hadn't: they took defenders on and drove into the box.

| Per 90 minutes on the wing | Euro 2020 | World Cup 2022 | Euro 2024 |
|---|---|---|---|
| Dribbles completed | 1.0 | 1.3 | 2.2 |
| Carries into the box | 1.3 | 1.1 | 2.4 |

That changed the whole team's attack. For every 100 times Spain reached the final third, they got into the penalty box **28 times, up from 21 and 19**. The old Spain would often work the ball wide, then pass it back and start again. The new Spain went for goal.

## Quick when it mattered

![How long after winning the ball Spain scored their open-play goals.](spain-euro-2024/part4.png)

The biggest change of all was in how quickly Spain scored after winning the ball.

At the 2022 World Cup, **none of Spain's 8 open-play goals came within 15 seconds of winning the ball**. The typical goal came after 70 seconds and 24 passes. They were the slowest of all 32 teams at the tournament for quick shots. Every goal was the end of a long, patient move.

At Euro 2024, **6 of their 12 open-play goals came within 15 seconds of winning the ball**. The typical goal took 17 seconds and 6 passes. They took more quick shots per 90 minutes than any other team.

That's a huge shift, so I checked it carefully. If you leave out every move that started from a set piece, the pattern still holds: 3 of 6 goals within 15 seconds at Euro 2024, against 0 of 5 at the World Cup.

But there's an important detail. Only **30% of Spain's shots came that quickly**, close to the tournament average. Spain led the tournament for quick shots because they had so many shots overall, not because they turned into a counter-attacking team. When a quick chance appeared, they took it. When it didn't, they still kept the ball.

One more surprise: Spain's high pressing, winning the ball near the opponent's goal, created plenty of shots but **no goals in any of the three tournaments**. Their quick goals came from winning the ball elsewhere and attacking fast, not from forcing mistakes in the opponent's box.

## What it means

Spain didn't throw away their identity. At Euro 2024 they still had more of the ball than almost anyone, still pressed hard, and still built up patiently by tournament standards.

What changed was the purpose. The old Spain kept the ball to control the game. The new Spain kept the ball to hurt the opponent. With two wingers who could beat a defender, and a willingness to attack quickly when the chance was there, the same possession became much more dangerous.

In that sense, the answer to the question is both. The style stayed recognisably Spanish. But it was sharper, quicker and more direct when it mattered, and that was enough to turn years of frustration into a trophy.

## Limits

- **Small samples.** Four to seven matches per tournament, and only 8 to 12 open-play goals each, is not much. The charts show every match or goal so the spread is visible.
- **Different opponents.** The opponent check relies on only a few reference matches per opponent.
- **First 90 minutes only.** Extra time and shootouts are left out, and matches are cut at a red card.
- **Different players.** Squads and coaches changed between 2021 and 2024. Some of the change is simply new players, such as Yamal and Williams, rather than a new plan. This shows how Spain's play changed, not why.
