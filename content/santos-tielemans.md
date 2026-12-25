---
title: Santos and Tielemans: complements or overlap?
short: Andrey Santos and Youri Tielemans have almost mirror-image profiles. Santos wins the ball and scores; Tielemans builds play and creates. Manchester United signed both in July 2026, and on paper they cover each other's gaps.
card: Two midfielders with almost mirror-image profiles.
section: archive
image: santos-tielemans/radar.png
data: FBref 2024/25 player statistics (via Kaggle): 117 midfielders in Ligue 1 and the Premier League with 900+ minutes
tools: Python, mplsoccer
links: Code on GitHub|https://github.com/rafizrayhan/Santos-Tielemans-Radar-Comparison
---

In July 2026, Manchester United signed two midfielders in the same week: **Andrey Santos** and **Youri Tielemans**. On the surface, they're very different signings. Santos is a 22-year-old Brazilian, signed after an outstanding loan season at Strasbourg, with his best years ahead of him. Tielemans is an experienced Belgian international in his late twenties, best known in England for the stunning long-range winner in Leicester's 2021 FA Cup final and for his seasons at Aston Villa.

When a club buys two players for the same area, the question is whether they fit together or get in each other's way. Two midfielders who both like to sit deep and pass sideways can make a team slow and predictable. Two who both bomb forward can leave the defence exposed. The best partnerships are built from players who do different things well.

**So do Santos and Tielemans complement each other, or do they do the same job?**

## How the radar works

I compared both players with **117 midfielders**: everyone listed purely as a midfielder in Ligue 1 and the Premier League with 900+ minutes in 2024/25. Santos's numbers come from his season at Strasbourg (32 league appearances, 2,855 minutes). Tielemans's come from Aston Villa (36 appearances, 3,026 minutes).

I measured six things, all per 90 minutes: tackles, interceptions, tackles and interceptions combined, goals, progressive passes and key passes. Each one is shown as a **percentile**, a score out of 100 against the other 116 midfielders. A percentile of 90 means better than 90% of them.

A **radar chart** puts those six percentiles on spokes around a circle. The further out each point, the better the player at that skill. Overlaying two players on one radar shows at a glance where they overlap and where they differ.

![Santos and Tielemans on one radar. Each spoke is a percentile against the 117 midfielders.](santos-tielemans/radar.png)

## Mirror images

| Measure (per 90) | Santos | Tielemans |
|---|---|---|
| Tackles | 93rd | 56th |
| Interceptions | 50th | 20th |
| Tackles and interceptions | 86th | 40th |
| Goals | 94th | 62nd |
| Progressive passes | 54th | 92nd |
| Key passes | 54th | 89th |

The two shapes on the radar are almost opposites.

**Santos is strong where Tielemans is weaker.** He made about 3.5 tackles per 90 minutes, against a typical midfielder's 2.3, and scored 10 league goals, about 0.32 per 90, more than four times the typical midfielder's rate. He wins the ball and he finishes moves.

**Tielemans is strong where Santos is average.** He made about 7 progressive passes per 90 minutes, against a typical 4.7, and about 1.8 key passes per 90, more than twice the typical rate of 0.8. He moves the ball forward and creates chances for others.

Neither is a complete midfielder on his own. Tielemans was in the bottom fifth for interceptions, and below average for tackles and interceptions combined. Santos was only average at passing forward and at creating chances. But together, **they cover every part of central midfield on this chart**.

## How they might work together

On paper, the partnership almost designs itself. Santos plays the more physical role: pressing, winning the ball back and making late runs into the box, where his goal threat is most useful. Tielemans plays the deeper, more controlled role: receiving the ball from the defence, turning, and finding passes into the forwards.

That's a classic pairing in modern football: a "destroyer" with energy and a "creator" with vision. United have had versions of it before, and so have many title-winning sides.

## What it means

On paper, United's two signings are a good fit. Their strengths cover each other's weaknesses, and there's very little overlap.

Whether it works on the pitch depends on things a radar can't show. How well do they read each other's movement? Can Tielemans cover enough ground when Santos pushes forward? Will Santos keep scoring at this rate in the Premier League, against tougher opposition than he faced in France? Those are questions for the season, not the spreadsheet.

## Limits

- **Six measures only.** A radar shows a few things well, but leaves out positioning, pressing, dribbling and much more.
- **Different leagues.** Santos's numbers come from Ligue 1, Tielemans's from the Premier League, and the standard is different.
- **One season.** Santos's goalscoring in particular may not repeat; goal rates for midfielders are noisy over a single season.
