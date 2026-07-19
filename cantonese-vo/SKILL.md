---
name: cantonese-vo
description: Use when turning a finished Chinese/Cantonese script into voiced audio (podcast VO, video narration), when the user asks for 配音/出聲/VO/旁白, or when chunked TTS output needs assembling into a final mp3 with duration verification.
---

# Cantonese VO — 廣東話配音生產線(稿 → mp3)

## 質感上限(開工前必須申報畀用家)
本 pipeline 用 edge-tts(免費 Microsoft neural voices):**新聞朗讀級**——流暢自然、發音準,但語氣平均、冇戲劇起伏,唔識自己加懸念感/陰謀感。要情緒演繹(真說書感)→ ElevenLabs v3(付費),須用家批准先開。交付時要同用家講明呢個上限,唔准出咗貨先認。

## 聲庫(廣東話)
| Voice | 性別 | 質感 |
|---|---|---|
| zh-HK-WanLungNeural | 男 | 沉穩,啱歷史/政治/懸疑題材 |
| zh-HK-HiuMaanNeural | 女 | 平和 |
| zh-HK-HiuGaaiNeural | 女 | 偏亮 |

其他中文:`edge-tts --list-voices | grep zh-` 有 zh-TW/zh-CN 全表。

## 流程(六步,一步都唔准跳)
1. **淨稿提取**:剷走 timestamp(`[mm:ss]`)、(史料)(演繹)(後世歸納)類標記、段落標題——淨返口播字。括號註記唔剷會被照讀出嚟。
2. **樣版先行**:攞開場頭三句,每把候選聲各出一個 sample,自動開檔畀用家揀(聲+語速一次過定案,唔好合成完先嚟改)。
3. **語速數學**:廣東話 1.0x ≈ 4.2 字/秒;1.2x(`--rate=+20%`)≈ 5.0 字/秒。預估時長=字數÷字速÷60,同目標長度對齊先開工;差好遠就返去改稿,唔係改速。
4. **分段合成**:**唔准成份稿一炮過餵**(長文 edge-tts 會 hang 死)。~450 字一段、段界跟句號,每段 3 次 retry——用 `scripts/synth_vo.py` 一條命令搞掂 4–6 步。
5. **串合+驗長**:ffmpeg concat(`-c copy`);ffprobe 驗實際時長 vs 預估,差 >10% 要查邊段出事。
6. **交付**:自動開檔+畀完整路徑;提醒用家:稿內引句/史實標記係佢哋 QA 責任,TTS 唔會幫你查。

## 一條命令
```bash
pip install edge-tts   # 另需 ffmpeg
python3 scripts/synth_vo.py --voice zh-HK-WanLungNeural --rate +20% \
  --infile vo_text.txt --out final.mp3
```

## 常見伏
- 全文一 call → hang 死(實測 5 分鐘 timeout)→ 必須分段
- 括號註記/舞台指示被讀出 → 步驟 1 剷清
- 路徑有空格(iCloud)→ 全部引號包住
- 個別 chunk 出 0-byte 檔 → script 已內建 retry,手動跑要自己驗每段 size
