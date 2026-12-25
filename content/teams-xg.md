---
title: Which teams beat their expected goals?
short: Premier League teams compared on goals against expected goals, goals conceded against expected, and points against expected points. Aston Villa won 13.9 more points than their chances suggested; Wolves won 15.4 fewer.
card: Every team's goals, goals against and points, compared with what their chances deserved.
section: archive
image: teams-xg/points.jpg
data: Understat Premier League team statistics for the full 2025/26 season (via Kaggle)
tools: Python, pandas, Matplotlib
links: Code on GitHub|https://github.com/rafizrayhan/EPL-Performance-xG-Analysis
---

The league table only shows results. But every football fan knows that results don't always reflect how a team played. Sometimes a side dominates and loses. Sometimes it's outplayed and wins. Over a season, some teams get more than they deserve and others less.

**Expected goals (xG)** is the most common way to measure that gap. Every shot is given a value between 0 and 1 for how likely it was to go in, based on thousands of similar shots: where it was taken from, the angle, the type of chance. Add up a team's shots and you get the number of goals an average team would have scored from those chances. Do the same for the shots it faced and you get **expected goals against (xGA)**. And from both, you can work out **expected points (xPTS)**: the points a team's chances would have earned on average.

I compared all 20 Premier League teams in the **2025/26 season** on all three. **Which teams did better, or worse, than their chances deserved?**

## The final table, and the table on chances

| Team | Points | Expected points |
|---|---|---|
| Arsenal | 85 | 79.9 |
| Manchester City | 78 | 74.0 |
| Manchester United | 71 | 64.4 |
| Aston Villa | 65 | 51.1 |
| Liverpool | 60 | 61.5 |
| Bournemouth | 57 | 60.3 |
| Sunderland | 54 | 42.0 |
| Chelsea | 52 | 58.8 |
| Crystal Palace | 45 | 53.9 |
| Tottenham | 41 | 49.2 |
| Wolves | 20 | 35.4 |

*Selected teams. Full results are in the charts below.*

At the top, the table and the chances agree. **Arsenal won the title and had the most expected points**, with Manchester City second on both. Arsenal deserved their championship.

## Attack: goals against expected goals

![Goals scored minus expected goals, by team.](teams-xg/attack.jpg)

The first chart compares each team's goals with its xG. A bar to the right means scoring more than the chances deserved; to the left, fewer.

The striking thing is that **almost every team scored fewer goals than their xG**. Only Tottenham (48 goals from 46.8 xG) and Burnley (38 from 36.9) scored slightly more.

**Crystal Palace were furthest below, 21.5 goals short**: 41 goals from chances worth 62.5. **Chelsea** were also far below, scoring 58 from 72.2. Both teams created plenty but couldn't finish.

## Defence: goals conceded against expected

![Expected goals against minus goals conceded, by team. Positive means conceding fewer than expected.](teams-xg/defence.jpg)

The defence chart is the mirror image. A bar to the right means conceding fewer goals than the chances against deserved.

Again, **almost every team conceded fewer than expected**. **Nottingham Forest conceded 13.7 fewer goals than their xGA**: 51 goals from chances worth 64.7. Only Tottenham conceded more than expected, 57 from 55.6.

## Why is almost everyone below their xG?

When nearly every team scores fewer goals than its xG, and nearly every team concedes fewer than its xGA, the most likely explanation isn't that 18 teams all had bad finishers and good goalkeepers. It's that **the xG values themselves ran high that season**. Across the whole league, teams scored 1,045 goals from chances worth about 1,162: roughly 10% fewer than the model expected.

That happens. Every xG model is built from past data, and if the game changes a little, or a season simply has more misses than usual, the model can drift. So the fairest way to read these charts is to **compare teams with each other, not with zero**. A team that was 5 goals under its xG was actually doing about average for this season.

## Points: who got more than they deserved?

![Actual points minus expected points, by team.](teams-xg/points.jpg)

Expected points turn all of that into the thing that matters: points.

**The biggest overachievers:**

- **Aston Villa won 13.9 more points than their chances suggested.** They finished 4th with 65 points; on their chances, they'd have had about 51, which would have put them around mid-table.
- **Sunderland won 12.0 more.** They finished a remarkable 7th as a promoted team with 54 points, but their chances were worth about 42, closer to a relegation battle.
- **Manchester United** won 6.6 more than expected, finishing 3rd.

**The biggest underachievers:**

- **Wolves won 15.4 fewer points than their chances deserved.** They finished bottom with 20 points and only 3 wins; on their chances, they'd have had about 35. That's still the second-worst in the league, but not a 20-point team.
- **Crystal Palace (8.9 fewer) and Tottenham (8.2 fewer)** both finished lower than their performances deserved.
- **Chelsea** won 6.8 fewer, finishing 10th with chances worth a place in the top six.

## What it means

Expected goals and points are a useful reality check on the league table, especially for predicting the next season. Teams that win far more points than their chances deserve, like Villa and Sunderland, often find it hard to keep it up: the narrow wins and fortunate results don't usually repeat. Teams that win far fewer, like Wolves, Palace and Chelsea, have reason to expect better.

It doesn't mean Villa and Sunderland didn't earn their success. Good defending, clinical finishing and a goalkeeper in form are all real. It just means some of it was built on results the chances didn't fully support.

## Limits

- **One xG model**, Understat's, which seems to have run high this season. Comparing teams with each other is fairer than comparing them with zero.
- **Season totals only.** There's no shot-by-shot or match-by-match detail.
- **Expected points ignore the score.** Teams that are winning often sit back and allow chances, which this method doesn't account for.
