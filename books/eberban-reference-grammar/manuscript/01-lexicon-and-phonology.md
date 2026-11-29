## 词法

Eberban 的词法使用 16 个辅音字母（`n r l m p b f v t d s z c j g k`）、5 个元音字母（`i e a o u`），以及字母 `h`、连字符 `-` 和引号 `[`、`]`，共 25 个符号。辅音中的 `n r l` 被归为（齿龈）响音，在 Eberban 的词法中十分重要。字母顺序为 `hnrlmpbfvtdszcjkgieaou`。同一字母连续出现多次，在语法上等同于只出现一次，不过非正式书写可以用重复字母表示语音中的延长。其他字符都按空格处理，数字除外（见[数字](https://eberban.github.io/eberban/books/refgram/book/grammar/numbers.html)）。引号也只有在外语引文语法中才有特殊作用，详见后文。

词形中经常出现由多个元音和 `h` 组成的串，本书称之为 **vhowels**（含 h 的元音串）。其中的 `h` 只能出现在两个元音之间。

书写时通常用空格分隔单词。只有以元音或响音开头的单词，前面必须有空格。

除外语引文外，Eberban 通常全部用小写书写。非正式书写可以用大写表示音量，例如喊叫。Eberban 本身没有标点符号，只要句子仍符合 Eberban 语法，非正式书写也可使用其他语言的标点。两个词之间必须有空格时，常用点号 `.` 让它们在视觉上连在一起。两侧都留有空格的一个或多个点号，通常表示说话时较长的停顿。连字符可以标明音节边界，保持单词完整，也可用于单词跨行时的断行。

### 词类

#### 助词

助词是承担语法功能的词，有两种形式：

- 以一个非响音辅音开头，后面只有元音串，如 `zi`、`mio`、`tiho`。
- 以响音或元音开头，由元音串和响音组成，末尾可以是元音或响音。两个响音不可相邻。因此 `anra` 既不构成助词，也不构成词根，因为以 `n`、`a` 或 `o` 开头的词只会是助词。例如 `a`、`on`、`ahu`、`nu`。

助词又分为若干族。同族助词的语法作用一致，含义各异。族名通常写成大写助词，如 `MI` 或 `VEI`，依惯例选用该族按字母顺序排在首位的助词。

其余各词都是**谓词词**，自身带有含义，如“猫”“语言”或“教”。谓词词分为以下几类。

#### 词根

词根是构成语言的基本单位，用于表达难以用其他方式表达，或用其他方式表达会过于冗长的含义。词根有两种形式：

- 以一个非响音辅音开头，后续由元音串以及至少一个响音、词中辅音对或三辅音组合构成，如 `ban`、`mana`、`cuina`、`marne`。
- 以一个合法的词首辅音对开头，后续有元音串，可包含任意数量的响音、词中辅音对或三辅音组合，也可以一个都没有，如 `bju`、`cpena`、`djin`。

三辅音组合是符合下列任一形式的三个辅音 `XYZ`：

- **词中对 + 词首对**。 `XY` 是词中辅音对，`YZ` 是词首辅音对，如 `pks`、`ktc`、`bgz`。
- **声母群 + 流音**。`XY` 是词中或词首辅音对，第二个辅音 `Y` 既不能是 `m`，也不能是响音。`Z` 是流音 `r` 或 `l`，如 `pkl`、`ptr`、`spl`、`str`。

响音只能出现在两个元音之间或词根末尾。词中辅音对和三辅音组合只能出现在两个元音之间。

##### 哪些辅音对合法

在辅音对规则中，辅音可归入以下彼此有重叠的类别：

- 咝音：`c s j z`。
- 塞音：`p b t d k g`。
- 擦音：`f v` 及咝音。
- 响音：`n r l`。
- 清浊：`b d g v z j` 是浊辅音，`p t k f s c` 是清辅音。`m n r l` 不参与清浊对立。

所有辅音对 `XY` 都受下列约束，与出现位置无关：

1. `X` 和 `Y` 必须不同。双写字母表示音长，不构成辅音对。
2. 若 `X` 和 `Y` 都有清浊之分，两者的清浊必须一致。
3. 两个咝音不能组成辅音对。
4. 响音后跟非响音时，该处是词界，整个字串在这里分成两个词。

5. `m` 后面不能接咝音之外的非响音，因为听起来太像 `n` 加辅音。

**词首辅音对**必须含有一个咝音，第二个辅音不能是响音。有两种形式：

- 非咝音的阻音 + 咝音，两者清浊一致。浊音：`bj bz dj dz gj gz vj vz`。清音：`fc fs kc ks pc ps tc ts`。
- 咝音 + 非响音（塞音、`f`、`v` 或 `m`），两者清浊一致，`m` 不受清浊限制。以浊咝音开头：`jb jd jg jv jm zb zd zg zv zm`。以清咝音开头：`cf ck cp ct cm sf sk sp st sm`。

其余合法的辅音对都是**词中辅音对**，有三种形式：

- 清浊一致的两个阻音，或阻音后接 `m`。浊音：`bd bg bv db dg dv gb gd gv vb vd vg`，以及 `bm dm gm vm`。清音：`fk fp ft kf kp kt pf pk pt tf tk tp`，以及 `fm km pm tm`。
- 非响音 + 响音。即任何非响音辅音后接 `n`、`r` 或 `l`，组成 `bl br bn cl cr cn dl dr dn fl fr fn gl gr gn jl jr jn kl kr kn ml mr mn pl pr pn sl sr sn tl tr tn vl vr vn zl zr zn`。
- `n` 与流音配对：`nl nr ln rn`。

![词首辅音对、词中辅音对和无效辅音组合](../figures/consonant-pairs.png)

图中浅蓝色表示词首辅音对，粉色表示词中辅音对，深灰色表示无效组合。深灰区注释依次说明清浊相混、双咝音、与“`n` + 辅音”过于相似，以及“响音 + 辅音”分属两个词等限制。图表的 `m` 行与正文允许 `jm`、`zm`、`cm`、`sm` 并不冲突：这些组合的末尾是 `m`。正文对 `m` 起首接咝音的表述与图表显示有出入，此处保留原文。

#### 借词

借词可以引入外语词汇或名称。它以元音 `u` 为前缀，其辅音组合规则比 Eberban 固有词宽松：

- 词首辅音对也可以出现在词中。
- 词中辅音对也可以出现在词首，因为它们紧跟借词前缀 `u`，容易连读。
- 响音或 `m` 加一个辅音，也算一个辅音对，整个组合不会使词在此分成两个词。
- 响音加一个词首辅音对，或加一个由辅音和响音组成的词中辅音对，也算三辅音组合，整个组合不会使词在此分成两个词。

借词前缀 `u` 后可以跟元音、单个辅音、词首或词中辅音对、三辅音组合或 `h`。如果前缀后第一个字母也是 `u`，须在该字母前加一个 `’`，将它与前缀分隔开。

借词必须以元音结尾，或者以元音加单个辅音结尾。该辅音不限于响音。书写时，借词后须有至少一个空格。说话时要在借词后停顿，把它与下一个词分开。

同样，词首的 `u` 前也须有至少一个空格，口语中用停顿或声门塞音表示。

#### 自由形式变量

自由形式变量让说话者自行定义谓词，受到的词形限制少于词根或专用助词。它遵循与借词相同的词法规则，前缀为 `i`。

#### 复合词

复合词可用多个其他类别的词组成新词。词首为 `e`、`en` 或 `er`，遵循与借词前缀 `u` 相同的规则。其构造方式将在[复合词](https://eberban.github.io/eberban/books/refgram/book/grammar/compounds.html)一节详细说明。

#### 示例

- 带常规空格：`a za ualis zue gali spie ebansa eberban`
- 仅采用必需的分隔：`aza.ualis.zuegalispie.ebansa.eberban`
- 含义：爱丽丝很高兴能用 Eberban 说话。
- 助词：`a`、`za`、`zue`
- 借词：`ualis`
- 自由形式变量：`ibar`（未出现在例句中）
- 词根：`gali`、`spie`
- 复合词：`ebansa`、`eberban`

#### 规则依据

在借词和可赋值名称之外，遇到非响音辅音或停顿，就意味着前一个词结束。若该辅音是词中辅音对的首字母，并且该辅音对不会被误判为新词的开头，则属于例外。空格可以防止以元音或响音开头的词并入前面的词。

这些简单规则使词的边界明确无歧义，这称为**自分割词法**（self-segregating morphology）。

## 音系

| 字母 | 国际音标 | 描述 |
| --- | --- | --- |
| `h` | <span lang="und-fonipa">[h]</span> | 声门送气音 |
| `n` | <span lang="und-fonipa">[n]</span>、<span lang="und-fonipa">[ŋ]</span> | 齿鼻音或软腭鼻音 |
| `r` | <span lang="und-fonipa">[ɣ]</span>、<span lang="und-fonipa">[ʁ]</span>（亦可用 <span lang="und-fonipa">[r]</span>、<span lang="und-fonipa">[ʀ]</span>） | 软腭或小舌擦音，也接受齿龈或小舌颤音 |
| `l` | <span lang="und-fonipa">[l]</span> | 边近音 |
| `m` | <span lang="und-fonipa">[m]</span> | 双唇鼻音 |
| `p` | <span lang="und-fonipa">[p]</span> | 清双唇塞音 |
| `b` | <span lang="und-fonipa">[b]</span> | 浊双唇塞音 |
| `f` | <span lang="und-fonipa">[f]</span> | 清唇齿擦音 |
| `v` | <span lang="und-fonipa">[v]</span> | 浊唇齿擦音 |
| `t` | <span lang="und-fonipa">[t]</span> | 清齿或清齿龈塞音 |
| `d` | <span lang="und-fonipa">[d]</span> | 浊齿或浊齿龈塞音 |
| `s` | <span lang="und-fonipa">[s]</span> | 清齿龈咝音 |
| `z` | <span lang="und-fonipa">[z]</span> | 浊齿龈咝音 |
| `c` | <span lang="und-fonipa">[ʃ]</span>、<span lang="und-fonipa">[ʂ]</span> | 清舌冠咝音 |
| `j` | <span lang="und-fonipa">[ʒ]</span>、<span lang="und-fonipa">[ʐ]</span> | 浊舌冠咝音 |
| `k` | <span lang="und-fonipa">[k]</span> | 清软腭塞音 |
| `g` | <span lang="und-fonipa">[ɡ]</span> | 浊软腭塞音 |
| `i` | <span lang="und-fonipa">[i]</span> | 闭前元音 |
| `e` | <span lang="und-fonipa">[ɛ]</span>、<span lang="und-fonipa">[e]</span> | 中前元音 |
| `a` | <span lang="und-fonipa">[a]</span>、<span lang="und-fonipa">[ɑ]</span> | 开元音 |
| `o` | <span lang="und-fonipa">[o]</span>、<span lang="und-fonipa">[ɔ]</span> | 中后元音 |
| `u` | <span lang="und-fonipa">[u]</span> | 闭后元音 |

发出以元音或响音开头的词之前，必须停顿或发一个声门塞音 <span lang="und-fonipa">[ʔ]</span>。

连续的元音分属不同音节，但允许分别用滑音 <span lang="und-fonipa">[j]</span>、<span lang="und-fonipa">[w]</span> 伴随或代替 <span lang="und-fonipa">[i]</span>、<span lang="und-fonipa">[u]</span>。

允许空格的位置，可以用两侧各有空格的一个或多个 `n` 表示犹豫，发音为 <span lang="und-fonipa">[n̩]</span>。

如果一对辅音难以连读，口语中可在它们之间插入央元音 <span lang="und-fonipa">[ə]</span>，书写时没有对应符号。

`[` 和 `]` 用于外语引文语法时，都读作硬腭搭嘴音 <span lang="und-fonipa">[ǂ]</span>，给引文的起点和终点加上鲜明的标记。

### 示例

- 句子：`a za ualis zue gali spie nnnn ebansa eberban`
- 发音：<span lang="und-fonipa">[ʔa za ʔualis zue ɡali spie .. n̩ː .. ʔebansa ʔeberban]</span>

非常感谢 zuna 提供发音录音！

> 译注：原 PDF 显示了音频图标。可在[在线参考语法的音系一章](https://eberban.github.io/eberban/books/refgram/book/morphonology/phonology.html)收听录音。
