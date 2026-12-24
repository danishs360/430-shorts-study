# 430 YouTube Shorts: hits against flops

The list of Shorts and labels behind [We compared 430 Shorts](https://tallyreel.com/blog/430-shorts-study).

For each of 43 English YouTube channels, this compares the 5 most viewed and 5 least viewed Shorts posted between May 12 and October 29, 2026: 215 hits and 215 flops.

## Main results

| | Hits | Flops | p |
|---|---:|---:|---:|
| About a famous person | 34 of 215 (16%) | 15 of 215 (7%) | below 0.001 |
| About an animal | 17 of 215 (8%) | 4 of 215 (2%) | about 0.002 |
| About a historical event | 15 of 215 (7%) | 27 of 215 (13%) | about 0.04 |
| Script has a turn in the middle | 98 of 119 (82%) | 104 of 121 (86%) | about 0.4 |
| Script loops back at the end | 19 of 119 (16%) | 13 of 121 (11%) | about 0.3 |

The p values come from shuffling the hit and flop labels inside each channel. 39 topic and title features were tested, so about 2 should pass 0.05 by luck. Only the famous person result also passes a Bonferroni correction (0.0013).

Run `python3 check.py` to recount everything. It needs no packages.

## Files

- `shorts.csv`: one row per Short, with its link, channel number, niche, group and labels.
  - `topic_` columns come from the title and up to the first 40 words, for all 430 Shorts.
  - `script_` columns come from the captions, where there were English captions.
  - `in_script_sample` marks the 240 Shorts (25 channels with at least 3 readable hits and 3 readable flops) used for the script results.
- `check.py`: the counts and the shuffle test.

View counts, titles and captions are not included. Open a link to see the current numbers.

## Limits

- This is a comparison, not an experiment. It does not show what causes views.
- An AI model (DeepSeek) made the labels without seeing the view counts. Some are debatable. Change one in the CSV and recount.
- The channels were picked by hand from channels that already had popular Shorts. Most are faceless, but not all.
- With 25 channels, the script comparison could only detect large differences, of roughly 15 points or more.

Made by Danish, who also makes [TallyReel](https://tallyreel.com), an AI video tool.
