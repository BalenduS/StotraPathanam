# Stotra Pathashala

A small web app for learning eleven stotras verse by verse, in Devanagari and Telugu, with meanings.

**Live:** https://balendus.github.io/StotraPathanam/

| Stotra | Source | Units |
|---|---|---|
| Ganesha Pancharatnam | Adi Shankaracharya | 5 verses + phalashruti |
| Sri Rudram (Namakam + Chamakam) | Krishna Yajur Veda, Taittiriya Samhita 4.5 and 4.7 | 73 sections |
| Guru Ashtakam | Adi Shankaracharya | 9 verses |
| Aditya Hrudayam | Valmiki Ramayana, Yuddha Kanda | 31 verses |
| Karthikeya (Subrahmanya) Bhujangam | Adi Shankaracharya | 33 verses |
| Shiva Stuti (Shambhu Stuti, recited by Shri Rama) | Brahma Purana, chapter 123 | 12 verses |
| Subrahmanya Ashtakam (Karavalamba Stotram) | Attributed to Adi Shankaracharya | 8 verses + phalashruti |
| Hanuman Chalisa (Awadhi) | Goswami Tulsidas | 2 dohas + 40 chaupais + closing doha |
| Durga Suktam | Taittiriya Aranyaka (Mahanarayana Upanishad) | 7 mantras + Durga Gayatri |
| Argala Stotram | Markandeya Purana (recited before the Durga Saptashati) | 27 verses |
| Vagdevi Stavah | Sri Sacchidananda Shivabhinava Nrisimha Bharati, Sringeri | 3 verses |

## Features

- Switch between Devanagari, Telugu, or both
- Meaning for every verse, plus key-word meanings for Ganesha Pancharatnam, Guru Ashtakam, Aditya Hrudayam, Karthikeya Bhujangam, Shiva Stuti, Subrahmanya Ashtakam, Durga Suktam, Argala Stotram and Vagdevi Stavah (Hanuman Chalisa has verse meanings)
- **Test recall** mode: blurs the verse except its first line; tap a line to check yourself
- **Sing along** (Vagdevi Stavah): plays the Sangeeta Sharada recording in YouTube's own embedded player and highlights each word as it is sung, with its meaning. Practise the full song, line by line or word by word (the video pauses for your turn, then repeats), at 1×, 0.75× or 0.5×. Word times are in `build/song_vagdevi.py`; the recording itself is not in this repo
- Mark verses as *Learning* or *Memorised*, review the ones in progress, resume where you left off
- Adjustable text size, light and dark themes
- Progress is saved in your browser's local storage (per device)
- Installable: on iPhone, open the live link in Safari → Share → **Add to Home Screen**; on Android, Chrome menu → **Install app**. The icon is a tripundra (three lines of vibhuti) with a kumkum bindu, in `icons/`.

## Text

Sanskrit text is taken from [sanskritdocuments.org](https://sanskritdocuments.org) (ITRANS files in `build/`), converted to Devanagari and Telugu with [indic_transliteration](https://pypi.org/project/indic-transliteration/). A few encoding typos in the Rudram file were corrected (listed in `build/rudram.py`). Rudram and Durga Suktam are shown without svara (accent) marks; learn the chanting from a teacher or a trusted recording.

English meanings are original plain-language translations written for this app.

## Rebuilding

```bash
pip install indic_transliteration
cd build
python3 extract.py && python3 rudram.py && python3 build.py   # writes data.json
python3 - <<'EOF'
d=open('data.json').read().replace('</','<\\/')
t=open('../index.html').read()
import re
t=re.sub(r'(<script id="data" type="application/json">).*?(</script>)',lambda m:m.group(1)+d+m.group(2),t,flags=re.S)
open('../index.html','w').write(t)
EOF
```

To edit a meaning, change the matching entry in `build/m_*.py` and rebuild.
