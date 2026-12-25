---
title: Does expected goals work outside Europe?
short: Expected goals models are mostly built on European football and then used everywhere. Tested on the Africa Cup of Nations and the Copa América, a model trained on World Cups and Euros worked well. Within the World Cups themselves, non-European teams scored 17% fewer goals than predicted.
card: Models trained on World Cups and Euros, tested on AFCON and the Copa América.
section: research
image: xg-conf/goals.png
data: StatsBomb open data: 7,509 non-penalty shots from six men's tournaments (World Cups 2018 and 2022, Euros 2020 and 2024, AFCON 2023, Copa América 2024)
tools: Python, logistic regression, random forest, XGBoost
links: Code on GitHub|https://github.com/rafizrayhan/xg-confederation-transfer
---

Expected goals (xG) has become one of the most used numbers in football. TV broadcasts show it at half-time. Clubs use it to judge strikers and scout transfers. Analysts use it to argue about which team deserved to win. It gives every shot a chance of going in, based on where and how it was taken: a tap-in from two yards might be worth 0.8, a shot from 30 yards 0.03.

But there's a question that rarely gets asked. **Where do those chances come from?** An xG model learns from past shots: thousands of them, each recorded with its position, type and whether it went in. And almost all of the shots used to build xG models come from European football: the big leagues, the Champions League, the European Championship.

Then those models are applied everywhere. To the Africa Cup of Nations. To the Copa América. To the Asian Cup. And increasingly, to federations in Asia and Africa that are starting to use data but have very little of their own to build models from.

That raises a real risk. What if football in other parts of the world produces different kinds of chances? Different defending, different pitches, different styles of play could all change how often a shot from a given spot goes in. If they do, a European-built model could be quietly wrong for half the world's football.

So this research paper asks: **does an xG model built on European-style data still work on football played elsewhere?**

This is a research paper I wrote as sole author. It matters to me personally: if federations like Bangladesh's are going to use data, they need to know whether the tools built elsewhere can be trusted on their football.

## The data

I used StatsBomb's free event data from **six men's international tournaments**: the 2018 and 2022 World Cups, Euro 2020 and Euro 2024, the 2023 Africa Cup of Nations (AFCON) and the 2024 Copa América. Together they contain **7,509 non-penalty shots**.

Using international tournaments is a deliberate choice. They're the one place where the same data company recorded matches from different continents in the same way, which makes a fair comparison possible.

## How I tested it

The test works like this:

1. **Train** xG models on the 2018 and 2022 World Cups and Euro 2020.
2. **Test** them on AFCON 2023 and the Copa América 2024: football the models have never seen, from Africa and South America.
3. **Check the calibration.** A well-calibrated model's predicted goals should match the real goals, not just in total but across every kind of chance. If it says a group of shots should produce 20 goals, they should produce about 20.

I built three different kinds of model, from simple to complex:

- **Logistic regression:** a simple, well-understood statistical model.
- **Random forest:** a machine-learning method that combines many decision trees.
- **XGBoost:** a more powerful machine-learning method, widely used in sports analytics.

Using three models matters. If they all agree, the result is about the football, not about a quirk of one method.

## A problem in the data

Along the way, I found something that could have ruined the whole study.

StatsBomb's data tags each shot with whether the shooter was **under pressure** from a defender. That's an important piece of information for an xG model, because shots under pressure go in less often. But the share of shots tagged as under pressure **rose from about 17% at the 2022 World Cup to about 30% at the most recent tournaments**, whatever the continent.

Football didn't suddenly become nearly twice as high-pressure in two years. That jump looks like a change in how the data was collected, not a change in the football. And it was dangerous for this study, because the test tournaments (AFCON 2023 and the Copa América 2024) were recorded after the change. Any difference the models found might have been caused by the new way of recording pressure, not by anything about African or South American football.

So I added a control: **Euro 2024**, a European tournament from the same period as the two test tournaments, recorded the same new way. If the models struggled on AFCON and the Copa América because of how the data was recorded, they'd struggle on Euro 2024 too. If they only struggled on the non-European tournaments, that would point to something about the football.

## Main result: the models work

On AFCON and the Copa América, **all the models were well calibrated**.

The simplest model, the logistic regression, **predicted 169 goals against 161 actually scored**: close enough to be explained by ordinary chance. The more complex models, the random forest and XGBoost, did no better.

Just as importantly, the things that make a chance good mattered in the same way in every tournament. **Distance from goal, the angle, the type of shot**: their effect on scoring was the same in Africa, South America and Europe. A shot from the edge of the box is about as likely to go in at the Copa América as at the Euros.

The test was strong enough to spot a model that was off by **about 20% in total goals**. It found nothing that large.

![Predicted and actual goals in the main test and the within-World-Cup test.](xg-conf/goals.png)

## A second test: within the World Cups

There was one more thing to check. The main test compared different tournaments, which still differ in many ways. To remove those differences, I ran a second test **inside the 2018 and 2022 World Cups themselves**: same tournaments, same data collection, same everything. I trained models on European teams' shots only and tested them on everyone else's.

Here there was a gap. **Non-European teams scored 17% fewer goals than the model predicted: 124 against 148.5.**

The shortfall was concentrated in low-quality chances. **From shots rated under 0.1 xG** (speculative efforts, long shots, tight angles), non-European teams **scored 31 goals against 53 expected**. From good chances, they scored about as expected.

Why? The data can't say for certain. One possible explanation is that at World Cups, non-European teams often face stronger European opponents, with better goalkeepers and better organised defences, which make low-quality chances even harder to score. That would fit the numbers. But the data can't prove it, and I've been careful not to claim more than it shows.

## What it means

For a federation like Bangladesh's, this is good news. An xG model built on European data can be trusted on football in its own continental competitions. The basic shape of a good chance is the same everywhere: get closer, get central, get a clean shot away. Federations don't need to wait until they have decades of their own data before they start using xG.

The World Cup gap is a useful reminder, though. Context, such as the strength of the opposition, may still matter, especially for long shots and half-chances. When a team from outside Europe plays against European opposition, the numbers may need a little more caution.

And the pressure-tagging problem is a lesson in itself. Data changes over time, and a study that ignored that could have found a difference between continents that was really a difference between data collection methods. Checking the data is as important as building the model.

## Limits

- **International football only.** Club football in each confederation may behave differently.
- **A detection limit.** Differences smaller than about 20% of total goals can't be ruled out.
- **Data collection changed over time**, which is why the design needed a same-era control.
- **One data provider.** All six tournaments were recorded by StatsBomb.
