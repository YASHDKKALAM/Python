# Python

Practice repo with three sections:

- `Basic Python/`: basic Python practice
- `Coding Problems/`: coding problem solutions
- `DSA/`: data structures and algorithms

---

## Git Cheat Sheet

Run all commands from the repo root: `C:\Users\ykm22\Desktop\Yash kalam Git`

### Everyday workflow (save and upload new work)
```powershell
git status                       # see what changed
git add -A                       # stage everything
git commit -m "Describe change"  # save a snapshot
git push                         # upload to GitHub
```

### Get the latest from GitHub
```powershell
git pull
```

### Check setup
```powershell
git remote -v                    # which GitHub repo is origin
git branch --show-current        # current branch
git log --oneline                # commit history
```

### Set or fix the remote URL
```powershell
git remote set-url origin https://github.com/YASHDKKALAM/Python.git
```

### First push of a new repo
```powershell
git branch -M main
git push -u origin main
```

### Stage only one file
```powershell
git add "Coding Problems/ConverToZigZag.py"
```
Put the path in quotes because it has spaces.

### Delete a file (locally and on GitHub)
```powershell
Remove-Item "path\to\file.py"
git add -A
git commit -m "Remove file"
git push
```

### Common problems

| Problem | Fix |
|---|---|
| `Repository not found` | Check the URL spelling with `git remote -v` and sign in as `YASHDKKALAM` |
| `remote origin already exists` | Use `git remote set-url origin <url>` instead of `git remote add` |
| Push rejected (`fetch first`) | `git pull --rebase`, then `git push` |
| Unrelated histories | `git pull origin main --rebase --allow-unrelated-histories` |
| `Unable to create '.git/index.lock'` | Close other git tools, then `Remove-Item ".git\index.lock"` |
| Empty folder not on GitHub | Add a file: `New-Item "DSA\.gitkeep" -ItemType File` |
| Folder shows as empty link on GitHub | It has its own `.git`. Remove it: `Remove-Item -Recurse -Force "folder\.git"` |
| Paths with spaces fail | Wrap the path in quotes |