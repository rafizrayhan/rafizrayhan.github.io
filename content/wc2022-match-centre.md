---
title: Who really played well at the 2022 World Cup?
short: An interactive Tableau dashboard of all 64 matches. Pick any game to see its shots, chances and passing, or step back to see which of the 32 teams created and stopped chances best. Champions Argentina come out on top on both.
card: All 64 matches in one interactive dashboard. Argentina were the best team on chances, not just results.
section: analysis
image: wc2022/tournament.png
data: StatsBomb open data: all 64 matches of the 2022 World Cup
tools: Python, Tableau
links: Open the dashboard|https://public.tableau.com/app/profile/rafiz.rayhan/viz/WorldCup2022MatchCentre/MatchReport
links: Code on GitHub|https://github.com/rafizrayhan/wc2022-match-centre
---

A World Cup is short. Seven games can make a team champions, and one bad afternoon can send a good side home. Germany found that out in Qatar, going out in the group stage for the second tournament running. Morocco found the opposite, becoming the first African team ever to reach a World Cup semi-final.

So results only tell part of the story. Did Morocco ride their luck, or were they genuinely better than people expected? Were Germany unlucky, or just poor? I wanted to build a place where anyone could look past the scoreline and answer questions like these: **who made the better chances, who gave fewer away, and how was each match really played?**

This dashboard covers all 64 matches of the 2022 World Cup, built from StatsBomb's free event data, which records every pass, shot, tackle and touch with its location on the pitch. It has two views: one for any single match, and one for the whole tournament.

## A quick word on expected goals

Most of the dashboard is built on **expected goals (xG)**. Every shot gets a value between 0 and 1 for how likely it was to be scored, based on thousands of similar shots: where it was taken from, the angle, whether it was a header, and so on. A penalty is worth 0.78. A tap-in from a yard out is worth close to 1. A shot from 30 yards is worth close to 0.

Add up a team's xG and you get a measure of how many good chances they created, which tells you more about how well they played than the score alone. A team that wins 1-0 with 0.3 xG against 2.5 was probably lucky. A team that loses 1-0 with 2.5 xG against 0.3 was probably unlucky.

## Every match, one click away

![The Match Report view. Pick a match and every chart updates.](wc2022/match_report.png)

Pick any match from a drop-down list and every chart updates:

- **A shot map**, showing where each team shot from. Bigger circles are better chances, and filled circles are goals.
- **An xG race**, a line that climbs every time a team takes a shot, by the value of that chance. It shows who was on top at each point of the match and when the goals came.
- **Both passing networks**, showing how each starting XI linked up. Each player sits at his average position, and the thicker the line between two players, the more often they passed to each other. A slider hides the weaker links so the main patterns stand out.
- **Match stats**: shots, shots on target, possession, pass accuracy, how much of the play was in the opponent's half, and how hard each team pressed.
- **The top performers**, ranked by the chances they took and created. Click a player to see only his shots on the map.

## The final, replayed

The final is the best example of what the match view shows. Argentina and France drew 3-3 after extra time, and Argentina won 4-2 on penalties. Many people call it the greatest World Cup final ever played.

![The final in the Python previews I drew before building it in Tableau: every shot, and how the chances added up.](wc2022/final.png)

The xG race tells the story in one line. For 80 minutes, Argentina were well on top: Messi's penalty and Di María's goal from a flowing counter-attack put them 2-0 up, and France barely had a shot. Then Mbappé scored twice in two minutes, a penalty and a volley, and the line for France shot up. In extra time, Messi scored again and Mbappé completed his hat-trick from another penalty.

Over the whole match, Argentina's chances added up to **2.76 xG and France's to 2.27**. Argentina were the better team on the day, but not by as much as the first 80 minutes suggested. A final that close deserved to go to penalties.

## The whole tournament on one page

![The Tournament Overview: every team's chances for and against, the top 10 players, and a table of all 32 teams.](wc2022/tournament.png)

The second view puts all 32 teams on one chart: chances created per match against chances allowed. The best teams sit where they create a lot and allow little. A table underneath lists every team's record, goals and xG, and clicking a team or a stage highlights it on the chart.

It shows several things that the results alone don't.

**Argentina were the best team on chances, not just the winners.** They created 13.9 xG and allowed only 4.2, a difference of **+9.7, the best at the tournament**. Their World Cup is remembered for drama, including a shock defeat to Saudi Arabia in their first game. But over seven matches, they were the most dominant team there.

**Brazil were almost as good, and went home in the quarter-finals.** Their difference was +8.7, and they allowed only 1.8 xG in five matches, the fewest of any team that got out of the group stage. They lost to Croatia on penalties.

**Germany had the third-best numbers and went out in the group stage.** Their xG difference of +5.3 was better than England's, Portugal's or France's. A shock defeat to Japan in their first match, despite creating far more, cost them.

**France reached the final with a much smaller edge** (+2.4). They allowed 9.4 xG, more than any other quarter-finalist. They had Mbappé, who scored 8 goals from chances worth just 4.2 xG, and that made the difference.

**Morocco and Croatia reached the semi-finals while being out-chanced.** Both allowed more xG than they created over the tournament. Morocco had only 39% of the ball on average and still beat Belgium, Spain and Portugal. Defending well, frustrating better teams and making their few chances count took them further than the numbers alone would suggest.

**Possession isn't everything.** Spain had the ball 75% of the time on average, by far the most at the tournament, and went out in the round of 16 to Morocco. Japan had only 36% and beat both Germany and Spain.

## The players

The top-10 chart ranks players by the chances they took and created, added together.

- **Lionel Messi led the tournament**, with 8.48 xG plus expected assists. He scored 7 and set up 3, and he was involved in almost everything Argentina did in attack.
- **Kylian Mbappé** was second, with 5.07. He was the top scorer, with 8 goals, almost double what his chances were worth.
- **Antoine Griezmann** didn't score, but created chances worth 2.54 expected assists from midfield, more than anyone except Messi. It was a reminder that France's run was built on him as much as on their forwards.
- **Harry Kane, Robert Lewandowski and Olivier Giroud** completed the top five.

## How it was built

I turned StatsBomb's raw event files, about 190 MB of data, into clean tables in Python. Before building anything in Tableau, I drew every chart in Python first to check that the numbers were right and that every team was attacking the right way.

The checks were strict. Goals counted from the events had to equal the final score in all 64 matches. Each xG race had to end at the team's total. Every team had to have exactly 11 starters, and every pass network at least 10 players. All of them pass.

## Limits

- **Small samples.** Group-stage teams played only three games, so their numbers move a lot with one result.
- **Penalty shootouts are left out**, and knockout games decided on penalties count as draws.
- **xG includes penalties** on the overview, so teams awarded several look a little stronger in attack.
- **Possession is estimated** from each team's share of passes, a common stand-in for time on the ball.
