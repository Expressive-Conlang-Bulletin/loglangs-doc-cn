## 显式绑定（VI／FI／SI／PE／KI／GI／BA）

### 选取左侧的原子槽位

如果说话者想操作普通链接不会选中的论元，例如及物性使链接选了其他槽位，或想操作 `O` 或 `U` 论元，就可以在谓词后用 `VI` 族助词增加绑定。助词后跟另一个谓词或谓词链，再用 `vei` 结束绑定，恢复前面介绍的链接方式。

> `vei` 是 `VEI` 族唯一的成员，归在独立于 `VI` 的一族。

`ve`、`va`、`vo`、`vu` 分别绑定相应的原子论元或通用论元。

```text
mi duna [vo mo vei] meon

mi(c, e) = [e 是说话者]
duna(c, e, a, o) = [e 把 a 给 o]
mo(c, e) = [e 是听者]
meon(c, e) = [e 是一个苹果]

mo₁(c, e) = mo(c, e)
meon₁(c, e) = meon(c, e)
duna₁(c, e, a, o) = duna(c, e, a, o) ∧ mo₁(c, o) ∧ meon₁(c, a)
duna₁ʷ(c, e) = ∃a∃o. duna₁(c, e, a, o)
mi₁(c, e) = mi(c, e) ∧ duna₁ʷ(c, e)
```

给定 `c`、`e`：`e` 是一位把一个苹果给听者的说话者。

要绑定同一个谓词的多个论元，需要使用 `FI` 族。它操作的谓词和最近一个尚未由 `vei` 闭合的 `VI` 相同。

`FI` 族沿用 `VI` 的元音模式。所以上例可以改写为 `duna [ve mi, fo mo vei] meon`，也可以写成 `duna [ve mi, fo mo, fa meon vei]`。

`FI` 族还有两个成员。`fehu` 绑定链中上一个 `FI` 或 `VI` 所绑定的槽位，`fahu` 则绑定下一个槽位。用 `fahu` 可以绑定四个以上槽位的谓词，尽管这种谓词应该很少见。`h` 分隔方向元音和方式元音。方向元音 `e` 表示同一槽位，`a` 表示下一个槽位。方式元音 `u` 表示共享，`i` 表示等价。

最后一个例子可省略末尾的 `vei`。前面的例子不能这样省略，否则 `mo meon` 会链接成一条链，改变原来的结构。

### 论元列表

可以在 `VI`／`FI` 和内部谓词之间写一个论元列表，列出零个或多个 `KI`、`GI` 或 `BA`，然后用 `be` 结束。此时绑定作用于列表中的论元，不直接作用于 `be` 后谓词的论元。

`KI` 包括所有以 `k-` 开头的助词，表示一个原子或通用论元 `x`，含义是 `ki(c, e) = [e 是变量 x]`。

用 `bo` 给 `KI` 变量赋值后，该值会在本文余下部分保持有效，直到再次赋值。定义的论元列表中列出的 `KI` 只在该定义内有效，并遮蔽外部同形的变量。在定义或被绑定的谓词内部，每次实例化时，`bo` 的赋值只在该谓词余下部分有效。对从未赋值的 `KI` 求值，结果为假。变量指向什么，由[谓词变换](https://eberban.github.io/eberban/books/refgram/book/logic/transformations.html)一节的回指规则确定。

`GI` 包括所有以 `g-` 开头的助词，表示一个谓词。其元数和类型由句中的用法推断。以 `gi-` 开头的 `GI` 采用不及物的共享链接，以 `ge-`、`ga-`、`go-`、`gu-` 开头的则采用及物链接。及物 `GI` 以 `-i` 结尾时，通过等价链接，否则通过共享链接，与词根的末尾 `-i` 规则相同。

如果某个论元不会在内部谓词中使用，可以在列表中用任意一个 `BA` 成员占位，将该论元跳过。

```text
mi dona [va ke be: mian etiansa ke]

mian(c, e) = [e 是一只猫]
etiansa(c, e, a) = [e 吃 a]

etiansa₁(c, e, a) = etiansa(c, e, a) ∧ ke₁(c, a)
etiansa₁ʷ(c, e) = ∃a. etiansa₁(c, e, a)
mian₁(c, e) = mian(c, e) ∧ etiansa₁ʷ(c, e)
mian₁ʷ(c) = ∃e. mian₁(c, e)
va₁(c, e) = ke₁(c, e) ∧ mian₁ʷ(c)
dona₁(c, e, a) = dona(c, e, a) ∧ va₁(c, a)
dona₁ʷ(c, e) = ∃a. dona₁(c, e, a)
mi₁(c, e) = mi(c, e) ∧ dona₁ʷ(c, e)
```

给定 `c`、`e`：`e` 是一位喜欢某样被猫吃的东西的说话者。

`BA` 也可以用在论元列表之外。这样会在列表末尾添加一个论元，并在当前位置直接使用它。`ba` 声明原子或通用论元（和 `KI` 一样），`bahi` 声明及物谓词论元，`bahe` 声明不及物谓词论元。`bai`、`baihi`、`baihe` 总是在整个句子的论元列表末尾添加论元，主要用于提问。

> 译注：原文此处把 `bahi` 类比为以 `gi-` 开头的 `GI`，把 `bahe` 类比为其他 `GI`，这与前文关于 `GI` 及物性的说明相反。两处各自明示的及物性在译文中照录。

所以上例可以缩写成 `mi dona [va be mian etiansa ba]`。

### 选取右侧的槽位及链接方式

如果只需绑定一个或两个槽位，使用 `VI`／`FI` 和多个论元列表很快就会变得冗长。可以把 `SI` 族的助词（所有以 `s-` 开头的助词）加在谓词前，覆盖默认的链接方式。

`se`、`sa`、`so`、`su` 选取各自元音对应的槽位。该槽位既用于与右侧谓词绑定，也是组合后谓词唯一向外暴露的论元。与右侧谓词默认通过共享绑定，末尾加 `-i` 则改用等价绑定。

```text
mian se etiansa bjan

bjan(c, e) = [e 很漂亮]
bjan₁(c, e) = bjan(c, e)
etiansa₁(c, e, a) = etiansa(c, e, a) ∧ bjan₁(c, e)
etiansa₁ʷ(c, e) = ∃a. etiansa₁(c, e, a)
mian₁(c, e) = mian(c, e) ∧ etiansa₁ʷ(c, e)
```

给定 `c`、`e`：`e` 是一只吃东西的猫，而且很漂亮。

`SI` 助词也可以有两个元音（`i` 除外）。两者依次指定要向外暴露的两个槽位，第二个元音同时指定与右侧谓词绑定的槽位。和单元音形式一样，默认通过共享绑定，末尾加 `-i` 则通过等价绑定。

```text
meon sae etiansa mian

mian₁(c, e) = mian(c, e)
etiansa₁(c, e, a) = etiansa(c, e, a) ∧ mian₁(c, e)
etiansa₁ʷ(c, a) = ∃e. etiansa₁(c, e, a)
meon₁(c, e) = meon(c, e) ∧ etiansa₁ʷ(c, e)
```

给定 `c`、`e`：`e` 是一个被猫吃的苹果。

`SI` 还有一种更通用的形式，可支持更多槽位和用法：

- `si` 后跟单个元音时，当前谓词成为**透明谓词**。它将右侧谓词绑定到该元音对应的槽位，并重新向外暴露右侧谓词的所有槽位。这主要用于带命题（零元）槽位的谓词，前后的谓词可以跨过它进行绑定。

- 其余形式以 `s` 开头，后跟一个或多个 `e/a/o/u`，或者单个 `i`。之后可以再加 `h` 和一个 `e/a/o/u`。前一串 `e/a/o/u` 指定要暴露的槽位，单个 `i` 表示一个槽位也不暴露。若有 `h`，它后面的元音指定与右侧谓词绑定的槽位。没有这一部分时，使用前面的最后一个 `e/a/o/u`。是否带末尾的 `-i` 决定采用等价绑定还是共享绑定。

例如：

- `sia`：使 `A` 槽位透明。
- `sea`：暴露 `E`、`A`，通过共享链接到 `A`。
- `seho`：只暴露 `E`，通过共享链接到 `O`。
- `saeoi`：按 `A`、`E`、`O` 的顺序暴露三个槽位，通过等价链接到 `O`。

### 选取左侧的谓词槽位

`ve`、`va`、`vo`、`vu` 用于谓词论元时，只会把它像原子论元一样与后续谓词共享。绑定的两个槽位必须具有相同的谓词论元类型。要为谓词论元提供定义，必须用 `vie`、`via`、`vio`、`viu` 或相应的 `FI` 助词。`FI` 族还有 `fehi`，绑定链中上一个 `FI` 或 `VI` 所绑定的槽位，以及 `fahi`，绑定下一个槽位。

上一章的 `tce mian` 等价于 `tce via mian`。以下例子展示用 `ve`、`va` 等助词进行共享绑定。

```text
mi katmi [va sae tuli mo]

katmi(c, e, A) = [e 希望 A（零元）为真]
tuli(c, e, A) = [e 需要 A（零元）为真]
mo(c, e) = [e 是听者]

mo₁(c, e) = mo(c, e)
tuli₁(c, e, A) = tuli(c, e, A) ∧ mo₁(c, e)
tuli₁ʷ(c, A) = ∃e. tuli₁(c, e, A)
katmi₁(c, e, A) = katmi(c, e, A) ∧ tuli₁ʷ(c, A)
katmi₁ʷ(c, e) = ∃A. katmi₁(c, e, A)
mi₁(c, e) = mi(c, e) ∧ katmi₁ʷ(c, e)
```

给定 `c`、`e`：`e` 是一位希望某个命题为真的说话者，听者需要为真的也是同一命题。

改用 `via` 时，含义随之改变：

```text
mi katmi [via sae tuli mo]

mo₁(c, e) = mo(c, e)
tuli₁(c, e, A) = tuli(c, e, A) ∧ mo₁(c, e)
tuli₁ʷ(c) = ∃e. ∃A. tuli₁(c, e, A)
katmi₁(c, e, A) = katmi(c, e, A) ∧ A ≡ tuli₁ʷ
katmi₁ʷ(c, e) = ∃A. katmi₁(c, e, A)
mi₁(c, e) = mi(c, e) ∧ katmi₁ʷ(c, e)
```

给定 `c`、`e`：`e` 是一位希望“有一位听者需要某个命题为真”这件事为真的说话者。

### 括号

`pe` 和 `pei` 像口语中的一对括号，把单个谓词或一个谓词链包起来，定义一个新谓词。括号的优先级高于链接。因此 `A B pe C D pei E F` 按 `A (B ([C D] (E F)))` 分组，普通链接的分组则是 `A (B (C (D (E F))))`。`pe` 后也可以加论元列表，定义这个新谓词的论元。

通常用 `VI`／`FI`／`SI` 比用 `pe` 和 `pei` 更简便。但有些场合需要括号，后面的章节会介绍。

### 多槽位 VI／FI

`VI` 和 `FI` 族还有包含多个 `E/A/O/U` 元音的形式，每个元音前都可以加 `I`。除最后一个元音外，每个 `E/A/O/U` 元音都从后续链中绑定单个谓词，最后一个元音绑定链的其余部分。

- `mi dona vao: mo, meon:` 我给你一个苹果。
- `mi kelo vaio: za ubob, sae coriu vihon:` 我感谢鲍勃让我拥有一辆车。
- `dzie veao: mi, meon, e uiuro sfia jo ta:` 我买苹果，总共花了 0.2 欧元。
