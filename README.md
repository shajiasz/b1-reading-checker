# B1 Reading Checker

A tiny, dependency-free Python tool that estimates how difficult an
English text is for a B1 learner. Paste in an article before you read it
and check whether it matches your level.

一个零依赖的小工具：把英文文章放进来，它会估算这篇文章对 B1 学习者
来说有多难，帮你在阅读前先判断难度是否合适。

## What it reports / 它会输出什么

- Word and sentence counts（词数和句数）
- Average sentence length（平均句长）
- Flesch Reading Ease score and a rough CEFR level estimate
  （易读性分数和大致的 CEFR 等级估算）
- Long words worth checking in a dictionary, with proper nouns such
  as Greenland filtered out（值得查词典的长单词，已过滤 Greenland
  这类专有名词）
- The most frequent content words, useful for pre-learning vocabulary
  （出现频率最高的内容词，适合提前预习）

## Usage / 使用方法

Requires Python 3.9 or newer. No installation needed.

```bash
python3 reading_checker.py examples/sample.txt
python3 reading_checker.py examples/sample.txt --json
```

Example output:

```text
Words: 66
Sentences: 5
Average sentence length: 13.2 words
Flesch Reading Ease: 79.4
Estimated level: Easy (around A2-B1)
Long words to check: equipment
Frequent words: walking (2), do (2), can (2), walk (2), ...
```

## Why / 为什么做这个

Reading material that is far above your level is discouraging, and
material that is too easy teaches little. This tool gives learners a
quick, honest difficulty check before they start — no account, no
tracking, works offline.

难度远超水平的材料容易让人放弃，太简单的材料又学不到东西。
这个工具让学习者在开始前快速判断难度，无需账号、不追踪、可离线使用。

## Limitations / 局限

The level estimate is a rough heuristic based on sentence length and
syllables. It does not know your personal vocabulary, so treat it as a
guide, not a verdict.

等级估算是基于句长和音节数的粗略推算，它不了解你个人的词汇量，
请把它当作参考，而不是结论。

## Contributing / 参与贡献

Issues and pull requests are welcome. Good first contributions:
better syllable counting, more sample texts, or translations of this
README. Run the tests before submitting:

```bash
python3 -m unittest discover -s tests
```

## Changelog / 更新记录

- v0.1.1 — Filter proper nouns (e.g. Greenland) out of the long-word
  and frequent-word lists. Found by testing on a real B1 reading text
  about maps.（过滤长词和高频词列表中的专有名词；问题来自一篇
  关于地图的 B1 阅读实测。）
- v0.1.0 — First release.（首个版本。）

## License

MIT — see [LICENSE](LICENSE).
