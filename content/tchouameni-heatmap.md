---
title: Where did Aurélien Tchouaméni play at Euro 2024?
short: A heatmap of every action Aurélien Tchouaméni made for France at Euro 2024. He covered a lot of ground, mostly just right of centre in midfield, protecting the defence and helping build play.
card: Every action Tchouaméni made at Euro 2024, on one pitch.
section: archive
image: tchouameni/heatmap.jpg
data: StatsBomb open data: Euro 2024, all of France's matches
tools: Python, mplsoccer, StatsBomb open data
links: Code on GitHub|https://github.com/rafizrayhan/Tchouameni-Heatmap-Euro2024
---

Aurélien Tchouaméni is one of the most highly rated defensive midfielders in the world. Real Madrid paid a reported €80m to sign him from Monaco in 2022, he's a regular for France, and he has won the Champions League. In 2026 he was linked with Manchester United, a club that has spent much of the last decade looking for a midfielder who can protect the back four and keep the team balanced.

Transfer rumours tend to come with highlight reels: a crunching tackle, a long-range goal, a pass that splits a defence. But highlights don't tell you what a player does for the other 89 minutes. For a defensive midfielder especially, the most important part of the job is often invisible: being in the right place, covering for teammates, and keeping the ball moving.

**So where does Tchouaméni actually play, and does that fit what United need?** A heatmap is one of the simplest ways to answer it.

## The data

StatsBomb, a football data company, has released free event data for every match at Euro 2024. It records every action on the pitch (every pass, carry, tackle, pressure and shot) with the exact location where it happened.

I took all six of France's matches at the tournament. France reached the semi-finals, where they lost 2-1 to Spain, the eventual winners. Across those six matches, **Tchouaméni was involved in 1,200 recorded actions**:

| Action | Count |
|---|---|
| Passes | 381 |
| Receiving the ball | 359 |
| Carries (running with the ball) | 328 |
| Pressing an opponent | 60 |
| Shots | 12 |
| Ball recoveries | 10 |
| Duels | 10 |
| Clearances | 8 |
| Fouls committed | 8 |

Those numbers alone tell you something. Most of his actions were on the ball: receiving it, passing it and carrying it. He wasn't just a destroyer who broke up play and gave the ball to someone else. He was a key part of how France built their attacks.

## How a heatmap works

A heatmap takes the location of every action and turns them into a picture. Where a player was involved often, the colour is bright. Where he was rarely involved, it fades away. It doesn't show how well he played, just where he played.

In the chart below, France are attacking from left to right. The bright areas show where Tchouaméni did most of his work, and each small dot is a single action.

![Every action by Tchouaméni at Euro 2024. The brighter the area, the more often he was involved there.](tchouameni/heatmap.jpg)

## What the heatmap shows

The brightest area is **just right of centre, in France's own half and the middle third of the pitch**. That's the classic zone for a defensive midfielder: in front of the centre-backs, slightly to one side, ready to receive the ball from the defence or step in to stop an opposition attack.

But the picture doesn't stop there. **His actions spread across both halves of the pitch** and across most of its width. He was involved deep in his own half, helping the defence, and in the opponent's half too, supporting attacks.

That's the footprint of a **high-coverage defensive midfielder**: a player who protects the back line but also covers a lot of ground and contributes to the team's build-up through the centre.

## Why it matters for United

For several seasons, United's problem in midfield has been balance. Their midfielders have often been either attackers who don't defend enough, or defenders who don't contribute much on the ball. When the midfield is stretched, opponents find space in front of the defence, and United concede chances from exactly the areas Tchouaméni tends to cover.

On this evidence, Tchouaméni's positioning matches what a team in that situation needs: a midfielder who sits in front of the defence but doesn't hide from the ball, who can be the first pass out of defence and the first line of protection when the ball is lost.

## What it means

The heatmap supports the case for him, but only part of it. It shows that he plays in the right areas and covers a lot of ground. It doesn't show whether he wins his duels, how accurate his passes are, or how he copes with a high-pressing Premier League opponent. Those are questions for more detailed data, and for video.

This was one of my first projects with event data, and it taught me something important: a good chart can show you where to look, but it rarely gives you the whole answer by itself.

## Limits

- **Position isn't quality.** A heatmap shows where a player was involved, not how well he played.
- **One tournament, six matches**, for France, in France's system. His role at Real Madrid may be different.
- **Event data only.** It records actions on the ball and pressures, not where he stood when the ball was elsewhere, which is a big part of a defensive midfielder's job.
