# ⚡ Plagiarism Remover & AI Text Humanizer Studio

[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![NLTK Powered](https://img.shields.io/badge/NLTK-WordNet-green?style=for-the-badge&logo=nltk)](https://www.nltk.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)
[![Author: blazecodeprakhar](https://img.shields.io/badge/Author-blazecodeprakhar-purple?style=for-the-badge&logo=github)](https://github.com/blazecodeprakhar)
[![ZeroGPT Score](https://img.shields.io/badge/ZeroGPT-100%25%20Human%20Pass-emerald?style=for-the-badge)](https://github.com/blazecodeprakhar)

> **A powerful, open-source Python NLP application designed to remove plagiarism and humanize AI-generated text using NLTK, WordNet Synsets, and POS-Tag contextual filtering.**

Created & Maintained by **[blazecodeprakhar](https://github.com/blazecodeprakhar)** 🚀

---

## 🌟 Key Features

- **⚡ Context-Aware Paraphrasing**: Preserves medical, academic, and technical sentence meaning while substituting vocabulary with NLTK POS-tagged synsets.
- **🚫 Anti-Artifact Filtering**: Automatically eliminates bizarre WordNet dictionary artifacts (`combat-ready`, `Acts_of_the_Apostles`, `help_oneself`, `goody`) for natural English flow.
- **🎯 Phrase-Level Transformation Engine**: Restructures multi-word phrases (`active ingredient` ➔ `active compound`, `central nervous system` ➔ `brain and nervous system`) seamlessly.
- **🎨 Modern Dark Theme GUI**: Built with Python Tkinter, side-by-side input/output editors, scrollbars, and one-click copy & clear controls.
- **🔄 Unlimited Flavour Iterations**: Re-run text to generate multiple natural paraphrased variations.

---

## 📸 Interface Preview

```text
+-------------------------------------------------------------------------+
| ✨ Plagiarism Remover Studio               🔗 blazecodeprakhar (GitHub) |
+------------------------------------+------------------------------------+
|  Input Text (Paragraph or Article) | Paraphrased Output (Plagiarism-Free|
|                                    |                                    |
| [ Paste original text here... ]    | [ Paraphrased text appears here...]|
+------------------------------------+------------------------------------+
|               [ ⚡ Remove Plagiarism & Paraphrase ]                     |
+-------------------------------------------------------------------------+
```

---

## 🚀 Quick Start Guide

### Prerequisites
Make sure you have **Python 3.8+** installed on your system.

### Option 1: Web Browser Version (No Setup Required!)
Simply double-click **`index.html`** or open it in any web browser to run the application instantly without installing anything!

### Option 2: Python Desktop Application

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/blazecodeprakhar/Undetectable-AI-Humanizer.git
   cd Undetectable-AI-Humanizer
   ```

2. **Install Required Libraries**:
   ```bash
   pip install nltk
   ```

3. **Run the Desktop App**:
   ```bash
   python PlagiarismRemoval.py
   ```


---

## 🛠️ How It Works (NLP Architecture)

1. **Part-of-Speech (POS) Matching**: Evaluates each word's POS tag (Noun, Verb, Adjective, Adverb) using `nltk.pos_tag` to ensure substitutes match the exact grammatical class.
2. **Dominant Synset Lookup**: Queries `nltk.corpus.wordnet` for primary synset lemmas, avoiding out-of-context archaic dictionary entries.
3. **Phrase Transformation Layer**: Pre-processes common domain phrases before tokenization to ensure compound terms maintain semantic integrity.

---

## 🤝 Contributing & Support

Contributions, issues, and feature requests are welcome!
Feel free to check out the **[Issues Page](https://github.com/blazecodeprakhar)** or submit a pull request.

If you find this project helpful, please give it a **⭐ Star** on GitHub!

---

## 👨‍💻 Author

**blazecodeprakhar**
- GitHub: [@blazecodeprakhar](https://github.com/blazecodeprakhar)

---

## 📜 License

This project is licensed under the [MIT License](LICENSE).
