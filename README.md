# 敘事工藝 storycraft — 由白紙到成品嘅知識片生產線(繁中版)

一套 Claude Code skills,將「平鋪 summary 式」嘅稿變成人哋真係會聽晒嘅故事,
再直接出埋配音成品。覆蓋知識片、podcast、reels——拆書・拆經典・歷史敘事,
中文/廣東話內容。English version: 見 [storycraft](https://github.com/ling9670/storycraft)。

## 包含兩個 skill

| Skill | 做咩 |
|---|---|
| `storycraft-zh/` | 敘事工藝:寫稿+審稿規則(翻轉承諾、title 公式、結構家族、loop 記帳、抽象→具體) |
| `cantonese-vo/` | 廣東話配音生產線:稿→TTS 分段合成→mp3(連可重用工具 `synth_vo.py`) |

## 由白紙到成品(四步)

1. **寫稿** — invoke `storycraft-zh`:起稿前四問 → 包裝層 → beat map → 全稿
2. **審稿** — 同一個 skill 嘅快速自查:loop 帳清零、高潮位、具體化貨幣、結尾爆位
3. **揀聲** — invoke `cantonese-vo`:三把 zh-HK 聲出樣版,聲+語速一次定案
4. **合成** — `synth_vo.py` 一條命令:分段 TTS → ffmpeg 串合 → 驗時長 → 成品 mp3

一條 20 分鐘廣東話 podcast(約 5000–6000 字),全程免費 TTS,由稿到 mp3 半個鐘內搞掂。

## Install

```bash
git clone https://github.com/ling9670/storycraft-skill
cd storycraft-skill
ln -s "$(pwd)/storycraft-zh" ~/.claude/skills/storycraft-zh
ln -s "$(pwd)/cantonese-vo"  ~/.claude/skills/cantonese-vo
```

Claude Code 會自動識別;觸發條件喺各自 SKILL.md 嘅 frontmatter。

## 質感上限(誠實申報)

配音用 edge-tts(免費 Microsoft neural voices)= **新聞朗讀級**:流暢自然,
但語氣平均、冇戲劇起伏。要真說書式情緒演繹,升級路線係 ElevenLabs v3(付費)。
敘事規則本身唔受此限——稿嘅質素同聲嘅質素係兩件事。
