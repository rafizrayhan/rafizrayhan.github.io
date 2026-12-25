---
title: Goals or xG: which one predicts next season?
short: If you want to guess how many goals a player will score next season, look at the quality of his chances, not his goals. Tested on 940 players across Europe's top five leagues, last season's expected goals predicted far better.
card: Tested on 940 players: last season's xG predicts next season's goals much better than last season's goals do.
section: models
image: next-goals/p2.jpg
data: FBref season data for the Big 5 leagues, 2023/24 to 2025/26 (via Kaggle): outfield players with 900+ minutes in back-to-back seasons
tools: Python, regression, random forest
links: Code on GitHub|https://github.com/rafizrayhan/big5-next-season-goals
---

Every summer, clubs, scouts, journalists and millions of fantasy football players try to guess the same thing: who will score next season?

The obvious place to look is last season's goals. A striker who scored 20 last year is probably a good bet for plenty this year. But goals are rare events, and they swing a lot with luck. A few deflections, a hot run of finishing in October, a goalkeeper's mistake or two, and a season can look much better than the player really was. The opposite happens too: a striker can get into great positions all season and keep hitting the post.

**Expected goals (xG)** tries to get around this. Instead of counting goals, it measures the quality of the chances a player got. Each shot is given a value between 0 and 1 for how likely it was to go in, based on thousands of similar shots: where it was taken from, the angle, whether it was a header or a volley. A player's xG is the number of goals an average finisher would have scored from his chances.

Analysts often say xG is a better guide to the future than goals. But that's a claim, and claims should be tested. **So which one actually tells you more about next season?**

## A fair test

The key to a fair test is to predict players the model has never seen. It's easy for a model to look clever on the data it learned from.

So I split the data in two:

- **Learning:** players who played 900+ minutes in both 2023/24 and 2024/25. The models learned how this season's numbers relate to next season's goals.
- **Testing:** players who played 900+ minutes in both 2024/25 and 2025/26. The models used 2024/25 numbers to predict 2025/26 goals for **940 players across Europe's top five leagues**, without ever having seen how those players did.

Everything is about non-penalty goals, because penalties depend on who takes them rather than on how well a player plays. And every prediction is a scoring rate, multiplied by the minutes the player actually played the next season. That way, the test measures how well a player scores, not how many games he gets.

## xG beats goals

I started with three simple guesses for each player's goals:

1. **Assume he's average** for his league and position.
2. **Use his goals per 90 minutes** from last season.
3. **Use his xG per 90 minutes** from last season.

![Three simple guesses at 940 players' 2025/26 goals. Smaller misses are better.](next-goals/p2.jpg)

| Method | Average miss per player |
|---|---|
| Assume every player is average | 1.71 goals |
| Last season's goals | 1.65 goals |
| Last season's xG | **1.38 goals** |

Using xG, the average miss was **16% smaller** than using goals. More strikingly, last season's goals were **barely better than assuming every player is average**. Knowing that a player scored 12 last season told you almost nothing more than knowing he was a forward in Serie A.

For forwards, where the stakes are highest, the gap was bigger: an average miss of 2.64 goals using last season's goals, and 2.23 using xG.

## Hot finishers cool down

Why are goals such a poor guide? Because the part of a player's goals that comes from beating his xG mostly doesn't last.

![Players split into four groups by how far their goals were above or below their xG in 2024/25, and what happened next.](next-goals/p3.jpg)

I split the 940 players into four groups by how much they outscored or underscored their xG in 2024/25.

- The **hottest finishers**, the quarter who most outscored their chances, scored 0.48 non-penalty goals per 90 minutes from chances worth only 0.33. **The next season, they scored 0.30**, almost exactly their xG. Their hot streak vanished.
- The **unluckiest** quarter went the other way. They scored only 0.23 per 90 in 2024/25, and improved to 0.27 the next season.

This pattern has a name in statistics: **regression to the mean**. Extreme results are often partly luck, and luck doesn't repeat. The chances a player gets are a much more stable sign of his ability than how many of them happen to go in.

## How much to trust each number

So should we ignore goals completely? Not quite.

![The best combination of xG and goals, and how every model did.](next-goals/p4.jpg)

When I let a model choose how much weight to give each, it put **79% of the weight on xG and 21% on goals**. In plain terms: trust xG about four times as much as goals. Goals still add a little, because some finishing skill does carry over from one season to the next. Just much less than people think.

I also tried more complicated models. I added each player's age, position and league. I tried a model designed for counting rare events like goals. I tried a random forest, a machine-learning method that can find complicated patterns. **None of them did meaningfully better** than the simple blend: the biggest improvement was 0.03 goals per player. Age, in particular, made no difference once xG was known.

That's a useful finding in itself. When the signal is mostly in one number, adding complexity doesn't help.

## Watch out for small samples

There's one more trap. A player with 1,000 minutes and a great xG rate may simply have had a lucky few months. A player with 3,000 minutes and the same rate is much more convincing.

![How much to pull low-minute players towards the average.](next-goals/p6.jpg)

A simple fix works well. Before working out each player's xG rate, **add 600 minutes of an average player for his position** to his numbers. For a player with 3,000 minutes, that barely changes anything. For a player with 900 minutes, it pulls his rate a long way back towards normal.

I chose the 600 minutes using only the learning data, then tested it on the 940 unseen players. It cut the average miss to **1.35 goals**, as good as any model I tried.

## How close did it get?

With the best simple approach, **78% of the 940 players were predicted within 2 goals** of what they actually scored in 2025/26. Forwards are harder to predict, because they score more: 53% were within 2 goals.

The biggest misses were the ones no model could see coming. **Harry Kane scored 26 non-penalty goals in 2025/26 when the model expected 12.** Moise Kean scored 6 when it expected 13. Changes of role, team or fitness move numbers in ways that last season's statistics can't predict.

## What it means

For scouts, fantasy managers and anyone arguing about a striker's form, the lessons are simple:

1. **Look at xG, not goals.** It's a much better guide to next season.
2. **Expect hot finishers to cool.** A player who scored far more than his chances deserved will probably score fewer next year.
3. **Expect unlucky finishers to improve.** The reverse is also true.
4. **Don't trust small samples.** Pull short runs of form back towards the average before judging them.
5. **Keep it simple.** A blend of xG and goals, adjusted for small samples, did as well as anything more complicated.

## Limits

- **One test season.** The results come from predicting one season, 2025/26. They're tendencies, not certainties.
- **Things no model sees.** Transfers, injuries and new roles change players' numbers.
- **Season totals only.** The data has no shot-by-shot or match-by-match detail.
- **One xG model.** The xG comes from Opta, through FBref. Other providers' xG would give slightly different numbers.
