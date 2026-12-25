---
title: Who could fix Man United's defence without breaking the bank?
short: Once United's style of play is allowed for, their real defensive gaps are full-backs who create and centre-backs who pass long and win headers. Two of the best fits play in the Eredivisie and cost around €14m each.
card: United's real defensive gaps, and Eredivisie defenders at €14m who match Premier League options at €35m to €45m.
section: recruitment
image: mufc-defence/fit_vs_value.png
data: Premier League 2025/26 match data (FPL-Core-Insights), Wyscout 2025/26 exports for the Eredivisie and Belgian Pro League, Transfermarkt values and reported contracts
tools: Python
links: Code on GitHub|https://github.com/rafizrayhan/mufc-defensive-recruitment
---

Every transfer window, the same question comes up at Manchester United: who do we need in defence? And usually, the answer that dominates the conversation is a famous name. A Champions League centre-back. A full-back from a title-winning side. Someone with a big reputation and an even bigger price tag.

I wanted to start from the other end. Instead of asking "who's the best defender we could buy?", I asked three questions in order:

1. **Where is United's defence actually weakest?**
2. **Whose contracts are running out, so the need is urgent?**
3. **Who could fill those exact gaps, at a sensible price?**

That's closer to how a modern recruitment department works. You don't shop for the best player. You shop for the player who fixes your specific problem, at a price that leaves money for the next problem.

## Step one: find the real gaps

The obvious way to find a defence's weaknesses is to compare its defenders' numbers with everyone else's: tackles, interceptions, clearances, blocks. But raw defensive numbers can be very misleading.

Here's why. A team that has the ball a lot spends less time defending. Its defenders make fewer tackles and clearances, not because they're worse at defending, but because they have fewer chances to do it. A centre-back at a team with 60% possession will always look less busy than one at a team with 40%.

So before comparing anyone, I **adjusted every defender's numbers for how much of the ball his team had** in each match. This is a standard method in football analytics: it boosts the numbers of defenders in possession-heavy teams and trims those in teams that sit deep, so that everyone is compared on a level field.

Then I compared United's defenders with every Premier League defender who played 900+ minutes in 2025/26: 68 centre-backs and 60 full-backs. Any area where United's defenders, weighted by their minutes, were below average counted as a gap.

![United's full-backs in 2025/26, compared with every Premier League full-back.](mufc-defence/united_fb.png)

The adjustment changed the story completely.

**Before it, United's centre-backs looked weak at clearing and blocking**, around the 37th and 39th percentiles. **After it, they were fine**, at the 54th and 55th. United had more of the ball than most teams, so their centre-backs simply faced fewer situations. Buying a big, old-fashioned blocker would have fixed a problem that didn't exist.

The real gaps were elsewhere:

| | United's gaps (squad percentile, where 50 is average) |
|---|---|
| **Centre-backs** | Accurate long passes (46), headers won (48) |
| **Full-backs** | Passes into the final third (38), crosses (41), dribbles (42), expected assists (43), ground duels won (44), chances created (47) |

At centre-back, United needed defenders who could **start attacks with long passes and win more headers**. At full-back, the problem was bigger: United's full-backs were below average at almost **every part of attacking play**. In a modern team, full-backs are often a major source of chances. United's weren't.

## Step two: check the contracts

Contracts add urgency. A gap is more pressing if the players currently covering it might leave soon.

| Player | Position | Contract ends |
|---|---|---|
| Luke Shaw | Left-back | 2027 |
| Harry Maguire | Centre-back | 2027 (with a one-year option) |
| Lisandro Martínez | Centre-back | 2027 (with a one-year option) |
| Harry Amass | Left-back | 2027 |
| Diogo Dalot | Right-back | 2028 (with a one-year option) |
| Noussair Mazraoui | Right-back | 2028 (with a one-year option) |

Both senior left-backs and two of the three main centre-backs are on deals ending in 2027. That makes **left-back and centre-back the priorities for summer 2027**.

## Step three: scout three leagues

Next, I looked at every defender with 900+ minutes in the **Premier League, the Dutch Eredivisie and the Belgian Pro League**. The two smaller leagues alone added 342 defenders. I kept those who would be 28 or under by August 2027, so that any signing would have years of value left.

Comparing players across leagues needs care. A great defender in the Netherlands isn't automatically a great defender in England, because the standard is lower. So I discounted the Dutch and Belgian players' numbers using Opta's league power rankings: roughly, a 90th-percentile Eredivisie defender counts as a 79th-percentile Premier League one.

Each defender then got a **fit score** for how well he covers United's specific gaps, with those gap areas counting double.

![Each defender's fit for United's gaps against his market value.](mufc-defence/fit_vs_value.png)

The chart above shows each defender's fit for United against his market value. The best signings sit top left: a high fit at a low price.

**The value sits outside the Premier League.** Jordan Bos at Feyenoord and Ryan Flamingo at PSV, both valued at around €14m, match or beat Premier League options costing €35m to €45m on United's gaps. That's not because Dutch defenders are secretly better. It's because Premier League clubs pay a big premium for players who have already proved themselves in England, and clubs in selling leagues like the Eredivisie price their players to sell.

## The realistic shortlist

A shortlist is only useful if the club can actually sign the players on it. So I added three practical rules: a value of **up to €40m**, **no players at direct rivals** (Arsenal, Chelsea, Liverpool, Manchester City and Tottenham), and **no players on loan**.

| Position | Player | Club | Age in Aug 2027 | Value |
|---|---|---|---|---|
| Left-back | Lewis Hall | Newcastle | 22 | €40m |
| Left-back | Jordan Bos | Feyenoord | 24 | €14m |
| Left-back | Neco Williams | Nottingham Forest | 26 | €28m |
| Left-back | Mauro Júnior | PSV | 28 | €7m |
| Centre-back | Ryan Flamingo | PSV | 24 | €14m |
| Centre-back | Sven Botman | Newcastle | 27 | €35m |
| Centre-back | Matte Smets | Genk | 23 | €10m |
| Right-back | Bart van Rooij | Twente | 26 | €9m |
| Right-back | Sergiño Dest | PSV | 26 | €22m |

Without the price and rival rules, a few bigger names appear, such as Pedro Porro at Tottenham and Malick Thiaw at Newcastle. They fit well, but they'd cost more or come from clubs unlikely to sell to United.

One more finding stood out: **right-back is the thinnest market**. Only four right-backs in the three leagues who were young enough cleared the minimum bar on United's gaps. The attacking right-back United need is genuinely scarce, which is worth knowing before a window starts.

## Step four: try to break it

Any shortlist depends on the choices behind it. How far below average does a number have to be to count as a gap? How much more should the gaps count than everything else? How hard should the Dutch and Belgian numbers be discounted? Change those choices and the list might change.

So I tried to break it. I rebuilt the shortlist **135 times**, using every combination of different settings for those questions, and counted how often each player made the list.

![How often each player made the shortlist across 135 different versions of the analysis.](mufc-defence/robustness.png)

**Lewis Hall, Jordan Bos, Neco Williams and Ryan Flamingo made the shortlist in all 135 versions**, and Sven Botman in 87%. Whatever reasonable choices you make, they come out as good fits. Those are the safest recommendations.

Others, like Mauro Júnior and Bart van Rooij, made it in only about half the versions. They're worth watching, but the case for them depends more on how you set the analysis up.

The test also showed which choices matter most. Setting a stricter minimum on every gap, or discounting the smaller leagues more harshly, changed the list the most. How much extra weight the gaps get mattered less.

## What it means

United don't need the most famous defenders available. They need **full-backs who create** and **centre-backs who build play and win headers**, and they need them at left-back and centre-back most urgently.

The best value for that is in the Netherlands. A combination like Jordan Bos and Ryan Flamingo would cost about €28m together and cover United's biggest gaps as well as Premier League options costing well over twice as much. If United want a Premier League-proven option, Lewis Hall is the strongest fit of all, though at the top of the budget.

None of that replaces scouting. A data shortlist can't tell you how a player handles a hostile away ground, whether he wants to move, or how he'd fit in the dressing room. What it can do is make sure the scouts are watching the right players, for the right reasons.

## Limits

- **Three leagues only.** La Liga, Serie A, the Bundesliga and Ligue 1 aren't included, because no free source had them with the stats United's gaps need.
- **Different data providers.** The Premier League and the other two leagues come from different sources, so only stats both count the same way are used.
- **League discounts are an assumption.** They're based on Opta's league power rankings, and the 135-version test shows how much they matter.
- **One season.** Even after adjustment, numbers partly reflect each player's team and system.
- **Values and contracts change.** They come from Transfermarkt and public reports as of autumn 2026. Market values are estimates, not transfer fees.
