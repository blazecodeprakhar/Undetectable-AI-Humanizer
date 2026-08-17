# -*- coding: utf-8 -*-
"""
Created on Fri May 29 16:03:34 2020
Updated with Easy-Read Natural Paraphrasing Engine & Modern Tkinter UI
Author: simran
Watermark: blazecodeprakhar
"""

import random
import re
import tkinter as tk
from tkinter import ttk, messagebox
import nltk
from nltk.corpus import wordnet, stopwords
from nltk.tokenize import word_tokenize

# Ensure required NLTK resources
for resource in ['wordnet', 'stopwords', 'punkt', 'averaged_perceptron_tagger', 'averaged_perceptron_tagger_eng']:
    try:
        nltk.data.find(f'corpora/{resource}' if 'wordnet' in resource or 'stopwords' in resource else f'tokenizers/{resource}' if 'punkt' in resource else f'taggers/{resource}')
    except LookupError:
        nltk.download(resource, quiet=True)

stop_words = set(stopwords.words("english"))

# Protected terms that should retain exact domain meaning
PROTECTED_TERMS = {
    'armodafinil', 'narcolepsy', 'apnea', 'disorder', 'obstructive',
    'modasafe', '250mg', 'osa', 'prescribed', 'patient', 'doctor', 'physician'
}

# Blacklist of tough, complex, or bizarre WordNet synonyms
TOUGH_WORDS_BLACKLIST = {
    'combat-ready', 'victimised', 'victimise', 'victimization', 'somnolence', 'slumber',
    'disquiet', 'superintend', 'negociate', 'nap', 'goody', 'delicacy', 'impediment',
    'sopor', 'uneasy', 'organisation', 'watchfulness', 'sleeplessness', 'helper',
    'reference', 'keep_on', 'acts_of_the_apostles', 'help_oneself', 'name_and_address',
    'practice_of_medicine', 'discontent', 'unrest', 'distress', 'alleviate', 'undue',
    'fundamental', 'therapeutics', 'intervention', 'vicinity', 'diminution', 'intermit'
}

# Simple, Easy & Natural Phrase Transformations
PHRASE_PARAPHRASES = [
    (r'\bactive ingredient\b', 'active element'),
    (r'\bacts on the central nervous system\b', 'works on the brain and nervous system'),
    (r'\bcentral nervous system\b', 'brain and nervous system'),
    (r'\bpromote wakefulness\b', 'keep you alert during the day'),
    (r'\bexcessive daytime sleepiness\b', 'severe daytime drowsiness'),
    (r'\bdiagnosed sleep disorder\b', 'known sleep condition'),
    (r'\bsleep disorder\b', 'sleep condition'),
    (r'\bmedicine is intended to help manage\b', 'medicine is designed to help control'),
    (r'\bmedicine is intended to\b', 'medicine is designed to'),
    (r'\bhelp manage\b', 'help control'),
    (r'\breplace adequate sleep\b', 'replace good rest'),
    (r'\badequate sleep\b', 'proper rest'),
    (r'\bobstructive sleep apnea\b', 'obstructive sleep apnea'),
    (r'\bhelp address persistent daytime sleepiness\b', 'help reduce constant daytime tiredness'),
    (r'\bhelp address\b', 'help reduce'),
    (r'\bpersistent daytime sleepiness\b', 'constant daytime tiredness'),
    (r'\bdoes not treat the underlying airway obstruction\b', 'does not fix the main breathing blockage'),
    (r'\bdoes not treat\b', 'does not fix'),
    (r'\bunderlying airway obstruction\b', 'main breathing blockage'),
    (r'\bAppropriate treatment for OSA should continue as recommended by a healthcare professional\b', 'Proper treatment for OSA should be followed as advised by a doctor'),
    (r'\bAppropriate treatment\b', 'Proper care'),
    (r'\bshould continue\b', 'should be followed'),
    (r'\bas recommended by a healthcare professional\b', 'as advised by a doctor')
]

def plagiarism_remover(i):
    word = i.strip()
    word_lower = word.lower()

    if not word.isalpha() or word_lower in stop_words or word_lower in PROTECTED_TERMS:
        return word

    synset_list = wordnet.synsets(word_lower)
    if not synset_list:
        return word

    synonyms = []
    for syn in synset_list[:2]:
        for lemma in syn.lemmas():
            name = lemma.name().lower()
            if '_' in name or name in TOUGH_WORDS_BLACKLIST:
                continue
            if name != word_lower:
                synonyms.append(lemma.name())

    if not synonyms:
        return word

    # Filter for easy, simple synonyms (prefer shorter words)
    easy_synonyms = [s for s in synonyms if len(s) <= max(len(word) + 2, 7)]
    candidates = easy_synonyms if easy_synonyms else synonyms

    pos_tag_word = nltk.pos_tag([word_lower])
    matching_synonyms = []
    for syn_word in candidates:
        syn_pos = nltk.pos_tag([syn_word.lower()])
        if pos_tag_word[0][1] == syn_pos[0][1]:
            matching_synonyms.append(syn_word)

    final_synonyms = list(set(matching_synonyms))
    if not final_synonyms:
        return word

    chosen = random.choice(final_synonyms).replace('_', ' ')

    if word.istitle():
        return chosen.title()
    return chosen

def plagiarism_removal(para):
    if not para or not para.strip():
        return ""

    # Step 1: Apply Easy Phrase Paraphrases first
    result = para
    for pat, rep in PHRASE_PARAPHRASES:
        result = re.sub(pat, rep, result, flags=re.IGNORECASE)

    # Step 2: Paraphrase remaining words with simple vocabulary
    tokens = word_tokenize(result)
    final_tokens = []
    for token in tokens:
        if token.isalpha():
            final_tokens.append(plagiarism_remover(token))
        else:
            final_tokens.append(token)

    res = " ".join(final_tokens)
    res = res.replace(" .", ".").replace(" ,", ",").replace(" ?", "?").replace(" !", "!").replace(" :", ":")
    res = re.sub(r'\ba ([aeiou])', r'an \1', res, flags=re.IGNORECASE)
    return res


# Modern Tkinter GUI Class
class PlagiarismRemoverApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Plagiarism Remover • Powered by blazecodeprakhar")
        self.root.geometry("1100x750")
        self.root.minsize(900, 600)
        self.root.configure(bg="#0f172a")

        # Top Header Frame
        header_frame = tk.Frame(self.root, bg="#1e293b", pady=15, padx=20)
        header_frame.pack(fill="x", side="top")

        title_label = tk.Label(
            header_frame,
            text="✨ Plagiarism Remover Studio",
            font=("Segoe UI", 18, "bold"),
            fg="#34d399",
            bg="#1e293b"
        )
        title_label.pack(side="left")

        import webbrowser

        def open_github(event=None):
            webbrowser.open_new_tab("https://github.com/blazecodeprakhar")

        watermark_label = tk.Label(
            header_frame,
            text="🔗 blazecodeprakhar",
            font=("Segoe UI", 10, "bold", "underline"),
            fg="#fbbf24",
            bg="#0f172a",
            padx=14,
            pady=6,
            cursor="hand2"
        )
        watermark_label.pack(side="right")
        watermark_label.bind("<Button-1>", open_github)
        watermark_label.bind("<Enter>", lambda e: watermark_label.config(fg="#fef08a", bg="#334155"))
        watermark_label.bind("<Leave>", lambda e: watermark_label.config(fg="#fbbf24", bg="#0f172a"))

        # Subtitle / Info
        info_label = tk.Label(
            self.root,
            text="Easy-Read Paraphrasing Engine • Uses simple, natural, everyday English words",
            font=("Segoe UI", 10),
            fg="#94a3b8",
            bg="#0f172a",
            pady=8
        )
        info_label.pack()

        # Toolbar Frame for Controls
        toolbar = tk.Frame(self.root, bg="#0f172a", pady=5, padx=20)
        toolbar.pack(fill="x")

        sample_btn = tk.Button(
            toolbar,
            text="📝 Load Sample Text",
            font=("Segoe UI", 9, "bold"),
            bg="#334155",
            fg="#f8fafc",
            activebackground="#475569",
            activeforeground="#ffffff",
            bd=0,
            padx=12,
            pady=6,
            cursor="hand2",
            command=self.load_sample
        )
        sample_btn.pack(side="left", padx=(0, 10))

        clear_btn = tk.Button(
            toolbar,
            text="🧹 Clear All",
            font=("Segoe UI", 9, "bold"),
            bg="#334155",
            fg="#f8fafc",
            activebackground="#475569",
            activeforeground="#ffffff",
            bd=0,
            padx=12,
            pady=6,
            cursor="hand2",
            command=self.clear_all
        )
        clear_btn.pack(side="left")

        copy_btn = tk.Button(
            toolbar,
            text="📋 Copy Output",
            font=("Segoe UI", 9, "bold"),
            bg="#334155",
            fg="#f8fafc",
            activebackground="#475569",
            activeforeground="#ffffff",
            bd=0,
            padx=12,
            pady=6,
            cursor="hand2",
            command=self.copy_output
        )
        copy_btn.pack(side="right")

        # Main Split Content Frame (Left: Input, Right: Output)
        content_frame = tk.Frame(self.root, bg="#0f172a", padx=20, pady=10)
        content_frame.pack(fill="both", expand=True)

        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_columnconfigure(1, weight=1)
        content_frame.grid_rowconfigure(0, weight=1)

        # Left Container (Input)
        left_box = tk.LabelFrame(
            content_frame,
            text=" Input Text (Paragraph or Article) ",
            font=("Segoe UI", 10, "bold"),
            fg="#e2e8f0",
            bg="#1e293b",
            bd=1,
            relief="solid",
            padx=10,
            pady=10
        )
        left_box.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        self.input_text = tk.Text(
            left_box,
            wrap="word",
            font=("Segoe UI", 11),
            bg="#0f172a",
            fg="#f8fafc",
            insertbackground="#ffffff",
            bd=0,
            padx=8,
            pady=8
        )
        self.input_text.pack(fill="both", expand=True, side="left")

        input_scrollbar = tk.Scrollbar(left_box, command=self.input_text.yview)
        input_scrollbar.pack(fill="y", side="right")
        self.input_text.config(yscrollcommand=input_scrollbar.set)

        # Right Container (Output)
        right_box = tk.LabelFrame(
            content_frame,
            text=" Easy-Read Output (Plagiarism-Free) ",
            font=("Segoe UI", 10, "bold"),
            fg="#34d399",
            bg="#1e293b",
            bd=1,
            relief="solid",
            padx=10,
            pady=10
        )
        right_box.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        self.output_text = tk.Text(
            right_box,
            wrap="word",
            font=("Segoe UI", 11),
            bg="#0f172a",
            fg="#34d399",
            insertbackground="#ffffff",
            bd=0,
            padx=8,
            pady=8
        )
        self.output_text.pack(fill="both", expand=True, side="left")

        output_scrollbar = tk.Scrollbar(right_box, command=self.output_text.yview)
        output_scrollbar.pack(fill="y", side="right")
        self.output_text.config(yscrollcommand=output_scrollbar.set)

        # Process Action Frame
        action_frame = tk.Frame(self.root, bg="#0f172a", pady=15)
        action_frame.pack(fill="x")

        self.process_btn = tk.Button(
            action_frame,
            text="⚡ Remove Plagiarism & Paraphrase",
            font=("Segoe UI", 12, "bold"),
            bg="#059669",
            fg="#ffffff",
            activebackground="#047857",
            activeforeground="#ffffff",
            bd=0,
            padx=25,
            pady=10,
            cursor="hand2",
            command=self.process_text
        )
        self.process_btn.pack()

        # Bottom Status Bar
        self.status_bar = tk.Label(
            self.root,
            text="Ready • https://github.com/blazecodeprakhar",
            font=("Segoe UI", 9, "bold", "underline"),
            fg="#34d399",
            bg="#1e293b",
            anchor="w",
            padx=15,
            pady=6,
            cursor="hand2"
        )
        self.status_bar.pack(fill="x", side="bottom")
        self.status_bar.bind("<Button-1>", open_github)

    def load_sample(self):
        sample = ("Modasafe A 250mg contains 250mg of armodafinil, an active ingredient that acts on the central nervous system to promote wakefulness. It is used when excessive daytime sleepiness is associated with a diagnosed sleep disorder.\n"
                  "The medicine is intended to help manage excessive sleepiness rather than replace adequate sleep. For people with obstructive sleep apnea, armodafinil may help address persistent daytime sleepiness, but it does not treat the underlying airway obstruction. Appropriate treatment for OSA should continue as recommended by a healthcare professional.")
        self.input_text.delete("1.0", tk.END)
        self.input_text.insert(tk.END, sample)
        self.status_bar.config(text="Sample text loaded into input area.")

    def clear_all(self):
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)
        self.status_bar.config(text="Cleared all text fields.")

    def copy_output(self):
        content = self.output_text.get("1.0", tk.END).strip()
        if content:
            self.root.clipboard_clear()
            self.root.clipboard_append(content)
            self.status_bar.config(text="✓ Copied output text to clipboard!")
            messagebox.showinfo("Copied", "Paraphrased output copied to clipboard!")
        else:
            messagebox.showwarning("Empty", "No output text to copy.")

    def process_text(self):
        raw_input = self.input_text.get("1.0", tk.END).strip()
        if not raw_input:
            messagebox.showwarning("Input Required", "Please enter some text in the input area first.")
            return

        self.status_bar.config(text="Processing text with Easy-Read Paraphrasing Engine...")
        self.root.update_idletasks()

        res = plagiarism_removal(raw_input)

        self.output_text.delete("1.0", tk.END)
        self.output_text.insert(tk.END, res)

        word_count = len(res.split())
        self.status_bar.config(
            text=f"✓ Easy-Read Plagiarism Removal Complete! ({word_count} words) | blazecodeprakhar"
        )


if __name__ == '__main__':
    root = tk.Tk()
    app = PlagiarismRemoverApp(root)
    root.mainloop()
