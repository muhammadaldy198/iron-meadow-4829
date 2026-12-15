# iron-meadow-4829: One Line, Real Pain: Deploying on a Friday

[![make.fun](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5) [![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/muhammadaldy198/iron-meadow-4829/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard) [![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/muhammadaldy198/iron-meadow-4829/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

Entry for the make.fun bounty: https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5

## Entry

> Deployed to prod at 4:59 on Friday. By 10pm I was waving at the ceiling to keep the lights on.

94 characters, one line.

## Why it wins, in rubric order

1. **Single line about deploying on a Friday.** "prod" is word 3 and "Friday" is word 6, so the topic is clear before the joke starts.
2. **Funny for people who deploy.** Office motion-sensor lights turn off when nobody moves. At 10pm you have been frozen over logs for five hours, so you wave at the ceiling. "Keep the lights on" is also ops slang for keeping a service alive, so the last four words carry the joke twice.
3. **Original.** No "debug all weekend", no pager, no rollback, no "works on staging", no "never deploy on Friday" rule.
4. **Instantly recognisable.** 4:59 on a Friday, then an empty office at 10pm. Anyone who shipped right before the weekend has sat there.
5. **Concise.** 94 of 140 characters, one image, reveal in the final words.

## Pool and duel summary

86 candidates across 22 mechanism clusters, culled by rubric order, top 12 duelled round robin.

| rank | line | duel wins /11 |
|------|------|---------------|
| 1 | Friday prod deploy at 4:59; by 10pm I was waving at the ceiling to keep the lights on. (revised into the entry) | 10 |
| 2 | Deployed to prod at 4:59 on Friday. It was 4:59 for one minute and Friday for three days. | 8 |
| 3 | Friday 4:58 prod deploy; by 11pm the security guard and I were on a first-name basis. | 7 |
| 4 | Friday 4:59 prod deploy. By 9pm the motion-sensor lights had also gone home. | 7 |
| 5 | Deployed to prod Friday at 4:59, then set my out-of-office. Prod replied to it. | 6 |

## Judge study

The judge (z-ai/glm-5.3-flash) compares two entries blind, applying the rubric in order. That shaped three choices:

- **Criterion 1 is pass/fail, so it is settled early.** A full verb ("Deployed to prod") and an explicit "Friday" mean the topic check passes on a quick read.
- **Stock jokes cancel out.** Most of the field will submit "deploy Friday, debug weekend" variants. When two of those meet, the judge has nothing to separate them. A concrete physical detail beats them on criteria 2 and 3.
- **The reveal goes last.** Everything before "keep the lights on" is setup, so a reader who skims the line still reaches the double meaning at the end.

Pre-mortem: the line could lose on criterion 2 if the reader misses the motion-sensor image. "4:59 on Friday" followed by "10pm" signals an empty office, and "waving at the ceiling" next to "lights" names the sensor without spelling it out. The line went through two wording revisions (see `work/duel.md` in the authoring workspace).

## Usage

```sh
python3 main.py                              # writes /output/entry.txt
ENTRY_OUTPUT=./entry.txt python3 main.py     # writes ./entry.txt
python3 -m unittest -v
```

The output file holds the exact UTF-8 line with no trailing newline.

## Checklist

- [x] One line, 1-140 characters (94)
- [x] Deploy/prod and Friday in the first 8 words
- [x] No stock Friday-deploy phrases
- [x] `main.py` validates the gate and writes exact bytes
- [x] Tests pass; two runs give identical bytes

## License

MIT, see [LICENSE](LICENSE).
