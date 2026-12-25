---
title: Does football have a hot hand?
short: In basketball, people believe a player who has just scored is more likely to score again. I tested whether the same is true for Premier League forwards over 11 seasons. It isn't.
card: Does one goal make the next more likely? Eleven seasons of shots say no.
section: archive
image: happy-feet/results.png
data: Understat shot data for the Premier League, 2014 to 2024: 32 high-volume forwards, 11,320 shots
tools: Python, regression
links: Code on GitHub|https://github.com/rafizrayhan/EPL-Happy-Feet-Analysis
---

Every football fan knows the feeling. A striker scores early, and suddenly everything he touches looks dangerous. Commentators say he's "on fire" or "full of confidence". Fans expect a second goal, then a third. A striker who has just missed a sitter, on the other hand, is said to have "lost his touch".

Basketball has a name for this: **the hot hand**, the belief that a player who has just scored is more likely to score with his next shot. It's one of the most famous questions in sports science. In 1985, a group of psychologists studied basketball shooting and concluded that the hot hand was an illusion: players' shots were no more likely to go in after a make than after a miss. For decades that was the accepted answer. Then, in the 2010s, other researchers found a subtle flaw in how streaks had been measured, and argued that a small hot hand does exist after all. The debate still isn't fully settled.

Football has barely been part of that debate. So I asked the football version of the question, and gave it a name: **"happy feet"**. **Does scoring make a player more likely to score with his next shot?**

## My guess before looking

Before collecting any data, I wrote down what I expected to find: **a weak effect, or none at all**.

The reason is that goals are rare. In basketball, about 45% to 50% of shots go in. In football, about 15% do. So a footballer has far fewer "makes" in a row to build a streak from, and far less signal for any streak effect to show up in. Even if happy feet existed, it would be harder to detect than the hot hand.

## The data

I used shot-by-shot data from Understat for **11 Premier League seasons, 2014/15 to 2024/25**. To make sure each player had enough shots to study, I kept forwards who took at least 30 shots in at least six seasons. That gave **32 high-volume forwards**, from Harry Kane, Mohamed Salah and Sergio Agüero to Jamie Vardy, Chris Wood and Danny Welbeck.

Together they took **18,987 shots**. Harry Kane alone took more than 1,500.

Across all 32 players, **16% of shots were scored**. The best finishers by this simple measure were Jamie Vardy (21%), Chris Wood (21%) and Callum Wilson (21%), all strikers who take most of their shots from close range.

## How I tested it

I borrowed the method directly from basketball hot hand research. It works in four steps.

**1. Work out each player's normal scoring rate.** For Vardy, about 21% of shots. For Wilfried Zaha, about 13%.

**2. Measure how far each shot's result was from that normal rate.** A goal by Vardy is well above his normal rate (he scored when he'd usually score only about one in five). A miss is a little below it.

**3. Look at the previous shot in the same match.** Was it above or below his normal rate?

**4. Check whether the two are linked.** If happy feet exists, a shot that went better than usual should be followed by another that goes better than usual.

Only shots in the same match count, because a streak only makes sense within a game. That meant dropping each player's first shot of every match, since there's no previous shot to compare it with. That left **11,320 shots** in the final test.

I also added controls for the type of shot: open play, penalty, corner or free kick, and whether it was struck with the foot or the head. That matters, because a striker who has just scored a penalty isn't necessarily "hot", and a header from a corner is very different from a shot in open play.

![The overall effect, and each player's result.](happy-feet/results.png)

## No happy feet

**Across all 32 players, there was no effect.** Whether a player's previous shot went in told you nothing about whether his next one would.

The controls made the model better at explaining shots in general: knowing whether a shot was a penalty, a header or a free kick explained about 6% of the variation in results, which is a lot for something as random as a single shot. But even with the controls in place, the streak effect was still nowhere to be found. That's an important check. It shows the test was sensitive enough to find real patterns; there just wasn't one for streaks.

## What about individual players?

Maybe happy feet is real for some players but not others. So I ran the same test separately for each of the 32 forwards.

**Two of them showed an effect: Son Heung-min and Roberto Firmino.**

But that's almost exactly what you'd expect by chance. When you run 32 separate tests, each with a 1-in-20 chance of a false alarm, you'd expect about 1.6 of them to look significant purely by luck. Two is barely more than that.

To account for that, statisticians use a stricter threshold when running many tests at once, known as a **Bonferroni correction**. With 32 tests, the bar becomes 32 times higher. After the correction, **only Firmino's result survived**.

So there may be something about Firmino's shooting patterns. He was a forward who often dropped deep and took shots in very different situations, and one player's result can also reflect quirks in his particular shots. But one player out of 32 is not evidence of a general effect.

## What it means

Strikers don't get "hot" in a way that shows up in the numbers. A player who has just scored isn't more likely to score with his next shot, and a player who has just missed isn't less likely.

My first guess, that football's low scoring would make any streak hard to find, held up. And the result fits the wider research on the hot hand: where streak effects exist at all, they're small, rare and don't carry across players.

That has a practical side. A manager who takes off a striker because "it's not his day" after a couple of misses, or a fan who expects a goal because a player "is on fire", is reacting to patterns that the data says aren't there.

## A lesson in checking

Halfway through this project, I found a bug. The match minute for each shot was stored as text rather than a number. That meant the shots were sorted in the wrong order: "10" came before "2", because text is sorted character by character. With the shots in the wrong order, the "previous shot" for many shots was actually a later one, and the whole test was broken.

I only caught it because I looked at individual players' match logs, shot by shot, before trusting the results. Once fixed, the order was right and the analysis could be trusted.

That's a lesson I've carried into every project since: **check the steps in between, not just the final answer**. A model can produce a clean-looking result from broken data, and nothing in the output will warn you.

## Limits

- **Within-match only.** The test looks at shots in the same match, not streaks across several games, which is what fans often mean by form.
- **Forwards with lots of shots only.** Players who shoot less often might behave differently.
- **Goals only.** The test treats every shot as a simple goal or no goal. A version using the quality of each chance (expected goals) would be a natural next step.
