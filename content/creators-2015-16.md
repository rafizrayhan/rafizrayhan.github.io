---
title: Who created the most in 2015/16?
short: Mesut Özil, Neymar, Marek Hamšík and Ángel Di María led their leagues for chances created, each in a different way. Per minute played, Di María created more than anyone in Europe's big four leagues.
card: Özil, Neymar, Hamšík and Di María: four ways to create, and one clear leader per minute.
section: stories
image: creators/maps.png
data: StatsBomb open data: every league match of 2015/16 in the Premier League, La Liga, Serie A and Ligue 1
tools: Python
links: Code on GitHub|https://github.com/rafizrayhan/statsbomb-creators-2015-16
---

Goals get the headlines, but someone has to make the chances. Every great striker has a creator behind him: the player who finds the pass through a crowded defence, whips in the cross, or slides the ball into the one patch of space that matters.

Creators are also harder to judge than strikers. A striker's job ends with a number: goals. A creator's job ends with someone else's shot, and whether that shot goes in has as much to do with the finisher as with the pass. A brilliant pass to a poor finisher earns nothing. A simple square ball to a great one earns an assist.

So I wanted to look at creators properly. I took the player who created the best chances in each of Europe's top four leagues in 2015/16 and asked: **how did each of them create, who created the most per minute, and how much did their teammates' finishing shape their assist totals?**

## Measuring creation fairly

The key measure is **expected assists (xA)**. Every shot has an expected goals (xG) value: the chance that a shot like it, from that spot and in that situation, goes in. Expected assists gives that same value to the player whose pass set the shot up. A pass that sets up a tap-in from two yards earns close to 1 xA. A pass that leads to a speculative shot from 30 yards earns close to 0.

The beauty of xA is that it doesn't care what the shooter did. It measures the quality of the chance the passer created, whether the shot went in or flew into the stand.

Using StatsBomb's free event data for all four leagues, the top creator in each was:

| League | Creator | Assists | Chances created | xA |
|---|---|---|---|---|
| Premier League | Mesut Özil (Arsenal) | 19 | 142 | 13.8 |
| La Liga | Neymar (Barcelona) | 12 | 94 | 13.7 |
| Serie A | Marek Hamšík (Napoli) | 11 | 92 | 8.8 |
| Ligue 1 | Ángel Di María (PSG) | 17 | 90 | 12.0 |

Serie A was close: Hamšík just edged his Napoli teammate Lorenzo Insigne.

This was the season **Özil came within one assist of Thierry Henry's Premier League record of 20**. Neymar was part of Barcelona's front three with Messi and Suárez. Hamšík was the heartbeat of the Napoli side that fed Higuaín's record-breaking season. And Di María was in his first season in Paris after a difficult year at Manchester United.

## Four different ways to create

![Where each creator's chances came from. Each line is a pass that led to a shot.](creators/maps.png)

Mapping every pass that led to a shot shows four very different creators.

**Özil created the most chances: 142**, far more than anyone else. About **a third of his expected assists came from set pieces**, mostly corners and free kicks. In open play, he drifted across the whole width of the pitch, finding pockets of space between the lines and playing passes into the box from almost anywhere.

**Neymar's chances came from close range**, in and around the penalty area. He did his creating in the most dangerous parts of the pitch, often after beating a defender, so the chances he set up were very high quality. That gave him the **highest open-play expected assists of anyone in the four leagues (12.8)**.

**Hamšík created from deeper**, mostly from the left half-space, the channel between the left winger and the centre. He was a midfielder who played forward passes into the attack, rather than a forward who set up teammates near goal.

**Di María played many diagonal passes from the right into the box**: the classic winger's ball, curled in towards the far post with his left foot.

## Di María created the most per minute

Season totals hide one thing. Di María played fewer minutes than the other three: 2,081, about two-thirds of a full season. So a fairer comparison is per 90 minutes.

| Per 90 minutes | xA | Assists | xA rank | Assists rank |
|---|---|---|---|---|
| Di María | 0.52 | 0.74 | 1st | 1st |
| Özil | 0.40 | 0.55 | 4th | 4th |
| Neymar | 0.39 | 0.34 | 5th | 28th |
| Messi (for context) | 0.37 | 0.48 | 7th | 7th |
| Hamšík | 0.24 | 0.30 | 46th | 40th |

*Ranks among 1,286 players in the four leagues with 900+ minutes and at least one chance created.*

**Di María ranked 1st for both expected assists per 90 minutes and assists per 90.** When he was on the pitch, nobody in Europe's top four leagues created more. Özil was 4th, Neymar 5th, and Messi, for context, 7th.

Hamšík's numbers per 90 were much lower. That reflects his role: he was a midfielder who did a lot more than create chances.

## Assists depend on the finisher

![Assists against expected assists for every player with 900+ minutes.](creators/baseline.png)

This is where the difference between assists and expected assists really matters. A pass can be perfect and still not become an assist if the shot is missed.

- **Özil had 5.2 more assists than his chances were worth.**
- **Di María had 5.0 more.**
- **Neymar had 1.7 fewer.** He ranked 5th for expected assists per 90, but only **28th for actual assists**.

Does that mean Özil and Di María were better creators than Neymar? Not really. It mostly means their teammates finished their chances better. Özil was feeding Olivier Giroud and Alexis Sánchez; Di María was feeding Zlatan Ibrahimović in one of the great finishing seasons. Neymar's chances, high quality as they were, happened to be missed more often.

**Expected assists measure the passer. Assists also measure the finisher.** Over one season, the gap between the two mostly reflects the people on the end of the passes, plus a bit of luck. It isn't a stable measure of the creator himself.

## What it means

When you judge a creator, look at the chances he makes, not just the assists. Neymar was one of the best creators in Europe that season, even though his assist count didn't show it. Di María, on a per-minute basis, was the best of all.

And the four of them show that there's no single way to create. You can do it from set pieces and pockets of space like Özil, by dribbling into the box like Neymar, from deep like Hamšík, or with crosses from the wing like Di María. What they share is the end result: putting teammates in positions to score.

## Limits

- **StatsBomb's definitions.** An assist here is a pass directly followed by a goal, which can differ from official counts.
- **One season.**
- **xA only counts passes that led to shots.** A great pass that nobody reached, or that a teammate failed to shoot from, doesn't count.
- **Missing matches.** The Ligue 1 data is missing three matches, so Di María's totals are slightly lower than his full-season figures.
