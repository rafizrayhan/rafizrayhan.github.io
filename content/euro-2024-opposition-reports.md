---
title: If you were England's analyst before the Euro 2024 final, what would you tell the coach about Spain?
short: Opposition reports for all 24 teams at Euro 2024, built like the ones a staff reads before a match. Spain's report shows a team that pressed higher than anyone and attacked mostly down the left.
card: Scouting reports for all 24 teams. Spain's shows a team that pressed higher than anyone else.
section: analysis
image: euro/overview.jpg
thumb: thumbs/euro-2024-opposition-reports.jpg
data: StatsBomb open data: all 51 matches of Euro 2024
tools: Python, HTML, CSS, JavaScript (first built in Power BI)
links: Open the reports|https://rafizrayhan.github.io/euro-2024-opposition-reports/
links: Code on GitHub|https://github.com/rafizrayhan/euro-2024-opposition-reports
---

It is the week of the Euro 2024 final. England have reached their second European Championship final in a row, and the opponent is Spain, the one team that has won every match at the tournament. Somewhere in England's camp, an analyst has a few days to answer the questions every coaching staff asks before a big game. How do they attack? How do they defend? Who do we have to stop? And where, if anywhere, are they vulnerable?

At a tournament there is no time for a 60-page dossier. Matches come every four or five days, players need rest, and the coach wants the main points on one page. That's the problem I set out to solve. I built an opposition report for every one of the 24 teams at Euro 2024, using every one of the tournament's 51 matches, and designed it so a coach could get the key messages in a couple of minutes and the detail in ten.

To show how it works, let's put ourselves in that England analyst's chair and read Spain's report.

## A quick word on the numbers

Most of the report is built on **expected goals (xG)**. Every shot is given a value between 0 and 1 for how likely it was to become a goal, based on things like distance, angle and the type of chance. A penalty is worth about 0.78; a speculative shot from 30 yards might be worth 0.02. Add a team's shots together and you get a measure of how many good chances they created, which tells you more about how well they played than the score alone.

The report also measures **pressing** (how quickly a team tries to win the ball back), **defensive height** (how far up the pitch they defend), and **where attacks go** (left, centre or right). Every number is shown with the team's rank out of 24 and the tournament average, so you never have to guess whether a figure is good or bad.

## Start with the whole tournament

![All 24 teams on one chart, by how they played and how good they were.](euro/all-teams.jpg)

The first page puts every team on one chart. You can compare any two measures, such as possession against pressing, and sort a table of all 24 teams by anything in it.

It shows at a glance where Spain sit: near the top on almost everything, but not alone. Portugal and Germany had numbers that were just as impressive on paper, and both went out in the quarter-finals. Germany were knocked out by Spain in extra time. That is a useful reminder before reading any report: good underlying numbers make winning more likely, not certain.

## Spain's report: the overview

![Spain's overview: the key numbers, their road to the final, and how they played when winning, level or losing.](euro/overview.jpg)

Spain won all seven of their games, scoring 15 and conceding 4. (The figures in the report cover the whole tournament, final included.) The numbers say it wasn't luck:

- They created the 3rd-best chances of the 24 teams, **1.51 expected goals per match**, against an average of 1.06.
- They allowed the 3rd-fewest, **0.81 per match**.
- They had 58% of the ball, 3rd of 24. Plenty, but not the most. Portugal and Germany both had more.
- They took almost 18 shots a match, against a tournament average of about 12.
- They scored 14 goals from their shots, from chances worth 10.6 xG, the best finishing at the tournament.

The overview also splits every match by the scoreline at the time. This is one of the most revealing parts of any report, because teams often play very differently when they are ahead. Over seven matches, **Spain spent only 32 minutes behind**. When the score was level, they were at their most dominant: 61% of the ball, and their opponents were held to about five shots per 90 minutes. Once ahead, they let the opponent have a little more of the ball and a few more shots, but kept control.

For England, that is an important clue. Spain are hard to beat when the game is level, and they are rarely behind. If England were going to win, an early goal would change the shape of the match more than usual.

## How they attack

![Where Spain's attacks went, and the analyst's notes the report writes from the data.](euro/attacks-notes.jpg)

**46% of Spain's attacks reached the final third down the left**, against 35% down the right. That might surprise anyone who watched the tournament, because the most talked-about player was the 16-year-old right winger, Lamine Yamal. The explanation is that Spain's build-up leaned left, through Marc Cucurella, Fabián Ruiz and Nico Williams, and then often switched to Yamal to finish the move.

When the shot came, it came from the middle: **84% of their open-play shots were taken from the central strip of the pitch.** Spain didn't cross aimlessly from wide areas. They used the wingers to stretch the opposition and then worked the ball back into the best shooting positions.

The players page shows who made that happen:

- **Lamine Yamal** set up 4 goals, more than anyone in the squad, and created chances worth 2.15 expected assists. He carried the ball forward 41 times, more than any other Spain player.
- **Dani Olmo** scored 3 and set up 2, despite only becoming a regular starter after Pedri was injured in the quarter-final.
- **Fabián Ruiz** scored 2 and set up 2 from central midfield, while also being one of Spain's busiest pressers.
- **Nico Williams** scored 2 and set up 1 from the left.

By chances created and taken per 90 minutes, Spain's biggest threats were Pedri (0.70) and Yamal (0.65). With Pedri out, England would have focused on Yamal, Williams and Olmo.

The report writes these attacking notes automatically for every team, so a coach can read the main points before looking at a single chart.

## How they defend

![Spain's defending page: how hard they pressed, how high they defended and where they won the ball.](euro/defending.jpg)

This is the page England's staff would have spent longest on. Spain **defended higher up the pitch than any other team**, 51 metres from their own goal on average, against a tournament average of 44. They **won the ball back in the final third 18 times a match, the most at the tournament** (average 12), and were the 2nd hardest-pressing team.

In plain terms: Spain didn't wait for opponents to come to them. When they lost the ball, their nearest players went straight back at it, and many of their best chances came from winning it back close to the opponent's goal. A team that likes to pass out from the back, as England often did under Gareth Southgate, is walking into exactly the kind of game Spain want.

## Set pieces

Spain won more than six corners a match, and 40% of them led to a shot. That is solid but not frightening. By chance quality from set pieces they ranked 9th of 24, a long way behind their ranking for open play. For an opponent who is likely to be second best in open play, dead balls are one of the few places where the gap closes.

## What I'd tell the coach

1. **Expect to be pressed high.** Building calmly from the back plays into Spain's strength. Have a plan to go past the press, not through it: a target for longer passes and runners ready to attack the space behind Spain's high line.
2. **Protect your right side.** Spain's attacks come down their left, so England's right-back and right-sided midfielder will be busy. But watch for the switch to Yamal on the other flank: England's left-back can't relax either.
3. **Crowd the middle of the box.** Spain get wide, but they shoot from central areas. Defenders who stay narrow and block the cut-back take away Spain's favourite chance.
4. **Set pieces are a chance.** Spain's set pieces weren't at the level of their open play. A well-worked corner could be worth more against Spain than against most teams.
5. **Score first if you can.** Spain were behind for only 32 minutes all tournament. Make them chase a game and they have to take more risks.

## What actually happened

Spain won the final 2-1. The match report page shows how closely it followed the script. Spain had 65% of the ball and 16 shots to England's 9, and created chances worth 1.79 expected goals to England's 0.73. Nico Williams scored early in the second half, England equalised through Cole Palmer, and Mikel Oyarzabal won it late on. England had their moments, but on the balance of chances, Spain deserved it.

## The rest of the report

Every team's report has six pages: Overview, Attacking, Defending, Set pieces, Match report and Players.

- **Attacking, Defending and Set pieces** have a match picker, so you can switch every chart to a single game and compare it with the team's tournament average.
- **Match report** shows any match in full: the score, how the chances built up minute by minute, who was on top in each 15-minute spell, both teams' passing networks and every player's numbers.
- **Players** has a profile for every squad member, with percentiles against players in the same role across the tournament. A percentile of 90 means the player was better than 90% of players in his position at that measure.

Pick any team and the whole site changes to its colours.

## Why I built it as a website

I first built the reports in Power BI, the tool many clubs use. But publishing a Power BI report online needs an organisational account, which most people don't have. So I rebuilt it as a website that anyone can open on a phone or laptop, with every chart drawn from the same data.

## Limits

- **No adjustment for opponent strength.** A team that played three weaker sides can look better than it is.
- **Small samples.** Eight teams played only three matches, and the site flags them. A tournament is a handful of games, not a season.
- **Event data only.** The data records what happens on the ball: passes, shots, tackles. It can't see off-the-ball movement or the shape of the team when the ball is elsewhere, which is a big part of what a real analyst would also watch on video.

A report like this doesn't replace watching matches. What it does is tell you which matches to watch, and what to look for when you do.
