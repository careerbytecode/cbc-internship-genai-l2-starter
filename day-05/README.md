# Day 5: Query rewriting

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day5.png)

> How: open Day 5 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day5.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Users say money back, docs say refund
- Add the docs' words to the question
- Measure before and after

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-genai-l2` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-genai-l2.git` (first time only), then `%cd cbc-internship-genai-l2` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p rag day-05` (it is fine if it is already there).
3. Make the file `rag/rewrite.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== rag/rewrite.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `rag/rewrite.py`. Colab: start a new cell with the line `%%writefile rag/rewrite.py`, paste the script under it and run the cell.
4. Make the file `day-05/use_rewrite.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-05/use_rewrite.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-05/use_rewrite.py`. Colab: start a new cell with the line `%%writefile day-05/use_rewrite.py`, paste the script under it and run the cell.
5. Run it from the repo folder: `python day-05/use_rewrite.py`. Colab: `!python day-05/use_rewrite.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day5.png`.
7. Open your Level 2 repo in Colab or VS Code and pull the latest files (`git pull`).
8. Add one synonym of your own to SYN.
9. Finish `day-05/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day5.png` and add the line `![output](output_day5.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 5: Query rewriting"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-genai-l2/tree/main/day-05 and check your files are there. Copy that address, paste it in the Day 5 box below and press Send. Day 6 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-genai-l2` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Rewrite your practice shop questions so search finds more right articles.

## Run
```
python day-05/use_rewrite.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
