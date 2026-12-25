---
title: How did Leicester create so much with so little of the ball?
short: Leicester won the 2015/16 Premier League with only 42% of the passing in their matches. An expected threat model of the whole season shows their secret wasn't where they won the ball, but how fast they attacked once they had it.
card: Leicester won the league with 42% of the passing. Their secret was speed, not territory.
section: stories
image: leicester/part3.png
data: StatsBomb open data: all 380 Premier League matches of 2015/16
tools: Python, expected threat (xT) model
links: Read it on Medium|https://medium.com/@rafiz.hridoy/how-did-5-000-1-leicester-actually-win-the-league-becc84101ecd
links: Code on GitHub|https://github.com/rafizrayhan/statsbomb-leicester-2015-16-xt
---

Leicester City's 2015/16 Premier League title is one of the great shocks in the history of sport. A year earlier, they had escaped relegation by winning seven of their last nine games. In the summer, they appointed Claudio Ranieri, a manager who had just been sacked by Greece after losing to the Faroe Islands. Bookmakers made them **5,000-to-1** to win the league. They won it by ten points.

The usual explanations are a mix of luck, spirit and a few brilliant individuals: Jamie Vardy's goals, Riyad Mahrez's dribbling, N'Golo Kanté seemingly everywhere at once. All of that is true. But there's a puzzle underneath it.

Leicester had very little of the ball. They had only **42% of the passing in their matches, 18th of 20 teams**. In modern football, teams with that little possession usually struggle to create good chances. Yet Leicester created the **second-best open-play chances in the league**, behind only Arsenal.

**So how did a team with so little of the ball create such good chances?** To answer it, I used a way of measuring ball movement called expected threat.

## Measuring how dangerous the ball is

Most football statistics measure the end of an attack: shots and goals. But most of the game is about getting the ball into dangerous positions in the first place. A pass from the halfway line into the space behind a full-back might not be counted anywhere in a basic stats sheet, yet it can be the most important moment of a move.

**Expected threat (xT)** is designed to measure exactly that. I built an xT model from all 380 matches of the 2015/16 season, using the free event data released by StatsBomb. It works like this:

1. **Split the pitch into zones**: a grid of 16 by 12.
2. **For each zone, work out how likely it is that having the ball there leads to a goal** within the next few actions. A zone near the opponent's penalty spot is very valuable. A zone in your own half is worth almost nothing.
3. **Value every pass and carry by how much it changes that likelihood.** A pass from a low-value zone into a high-value one "adds threat". A pass sideways in midfield adds almost none.

![How dangerous each zone is, and each team's threat added against the chances it created.](leicester/part1.png)

I checked that the model works. Across the 20 teams, the threat each team added over the season lines up closely with the quality of the chances it created and the goals it scored.

## The puzzle in numbers

On threat added, Leicester were mid-table: **10th**. Their passes and carries didn't move the ball into dangerous areas more than most teams.

But on the quality of their open-play chances, they were **2nd**. For every unit of threat they added, they created far more chances than anyone else: 0.77 expected goals, against 0.65 for the next team, Watford, and a league average of 0.53. **No team turned ball movement into chances so efficiently.**

That's the real puzzle. Leicester weren't moving the ball into dangerous areas more than other teams. They were turning the same amount of movement into much better chances.

## Less of the ball, more purpose with it

![Leicester against the other 19 teams on how they had the ball, where possessions started, and how they defended.](leicester/part2.png)

When Leicester did have the ball, they wasted none of it. **Every Leicester pass or carry added more threat than any other team's, 23% more than Southampton in second.** They didn't pass for the sake of keeping the ball. Almost every touch was aimed forward.

Defensively, they let opponents move the ball against them (15th for threat conceded) without letting them create much (6th fewest chances conceded). Teams could get the ball into Leicester's half. They just couldn't do much with it once they got there.

One obvious explanation is that Leicester pressed high and won the ball close to the opponent's goal, giving themselves short, easy attacks. But that isn't what happened. They were only **13th for possessions starting in the opponent's half**, and 16th for how dangerous their starting positions were. The extra quality of their chances didn't come from where they won the ball.

## Their edge was speed

![How quickly Leicester created their chances, compared with the other 19 teams.](leicester/part3.png)

This is where the model's blind spot becomes the answer.

Expected threat values a zone the same whether the defence is set or caught out. A pass into the box against ten defenders behind the ball is worth the same as a pass into the box against a back line that's still running back. In real football, those are completely different situations.

Leicester's whole game was built on the second kind. **They created 0.30 expected goals a match from shots within 10 seconds of winning the ball, the most in the league and almost three times the median (0.11).** The next best team was 43% behind. **37% of their open-play chances came that quickly**, against a median of 20%.

That wasn't just a habit of sitting back once they were ahead. When the score was level, they were still first for fast chances, and they beat the typical team's fast-chance rate in 26 of their 38 matches.

They led on both how often and how well. Leicester made **1.66 fast attacks a match**, the most in the league, and each one was worth more on average than almost anyone else's. Liverpool broke almost as often, but created much weaker chances when they did.

## What a Leicester fast attack looked like

The details paint a clear picture:

- **A typical fast attack had one pass.** Win the ball, one forward pass, shot.
- **They carried the ball more than they passed it** in those attacks, and their carries were the most dangerous in the league.
- **They went through the middle**, not down the wings.
- **They played lots of long balls but completed only 42%** of them, 19th in the league. Long balls weren't their main weapon. Carrying the ball forward at speed was.

And the moves that repeated most often all ended the same way: **Danny Drinkwater to Vardy, Mahrez to Vardy, Marc Albrighton to Vardy.**

## Who did it

![Who started Leicester's fast attacks, who moved the ball into danger, and who finished them.](leicester/part4.png)

**Riyad Mahrez and Jamie Vardy started the fast attacks, and Vardy finished them.** Possessions started by those two produced 37% of Leicester's fast chances.

Vardy was the key. Among 108 forwards, wingers and attacking midfielders in the league, **he got more chances from fast attacks per 90 minutes than anyone, twice as many as anyone outside Leicester**. His strike partner, Shinji Okazaki, was second.

Interestingly, Vardy didn't rank highly for receiving the ball in dangerous areas. That's another of the model's blind spots: it can only value the ball, not the run. Vardy's value was in the runs he made before the ball arrived, getting in behind defenders who weren't yet set.

**N'Golo Kanté won the ball back more than anyone in the league**, 13.0 times per 90 minutes, first of 320 players. But the possessions he started produced only 4% of the fast chances. Kanté's job was to win the ball. Others turned it into attacks.

## What it means

Leicester didn't need the ball, because they knew exactly what to do with it. Win it, carry it forward fast, and get it to Vardy before the defence was ready.

That's a style many teams have tried to copy since, and it explains why Leicester's title wasn't simply luck. They had found a way of attacking that the league couldn't stop, built on speed rather than possession.

It also carries a lesson about data. A model that only looks at where the ball is, and not at whether the defence is ready, would have missed the most important thing about the champions. The numbers are only as good as the questions you ask of them.

## Limits

- **xT ignores the defence.** It can't tell a set defence from one caught out, which is why speed had to be measured separately.
- **It only values the ball.** Runs without the ball, like Vardy's, and defensive pressure aren't credited.
- **One season.** The model is built from a single season of data, though it gives the same answers with a coarser grid, a finer grid, or when built from four leagues at once.
- **Small counts.** The passing links between Leicester's players are too few for a reliable passing network.
