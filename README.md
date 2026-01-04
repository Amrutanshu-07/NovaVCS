# NovaVCS

**NovaVCS** is a lightweight file versioning engine built from first principles in Python. The goal of this project is to understand how file history, snapshots, and parallel timelines can be modeled and implemented at a system level—without relying on existing versioning libraries.

This repository demonstrates core concepts such as content-addressed storage, snapshot-based history, and a command-line interface designed for learning and exploration.

---

## Features

* Repository initialization
* Content-addressed storage using SHA-1 hashing
* Compressed object storage
* Staging area (index)
* Snapshot-based commits
* Commit history traversal
* Line-by-line diff engine
* Snapshot checkout (time-travel)
* Branch creation and switching
* Clean command-line interface
* Safe JSON-based serialization (no `eval`)

---

## High-Level Design

NovaVCS models file history using immutable objects:

* **Blob** – Stores raw file contents
* **Tree** – Maps filenames to blob objects
* **Commit** – Stores snapshot metadata (tree reference, parent commit, message)

Each object is:

* Hashed using SHA-1
* Compressed before storage
* Stored in a local object database

Snapshots are connected through parent references, forming a traversable history that supports branching and restoration.

---

## Project Structure

```
NovaVCS/
├── novavcs/
│   ├── cli.py        # Command-line interface
│   ├── core.py       # Object storage and hashing
│   ├── objects.py    # Blob, Tree, Commit definitions
│   ├── history.py    # Log and checkout logic
│   ├── index.py      # Staging area (index)
│   ├── branches.py   # Branch management
│   ├── diff.py       # Diff engine
│   └── utils.py      # Utility helpers
├── novavcs.py        # Script entry point
└── README.md
```

---

## Getting Started

### Requirements

* Python 3.9+
* Works on Linux, macOS, and Windows

---

### Initialize a Repository

```bash
python -m novavcs init
```

---

### Add Files to Staging

```bash
python -m novavcs add file.txt
```

---

### Check Staging Status

```bash
python -m novavcs status
```

---

### Commit a Snapshot

```bash
python -m novavcs commit "Initial snapshot"
```

---

### View Commit History

```bash
python -m novavcs log
```

---

### Show File Differences

```bash
python -m novavcs diff file.txt
```

---

### Checkout a Previous Snapshot

```bash
python -m novavcs checkout <commit-hash>
```

---

### Branch Management

```bash
python -m novavcs branch experiment
python -m novavcs switch experiment
python -m novavcs branches
```

---

## Example Workflow

```bash
echo "Version 1" > a.txt
python -m novavcs add a.txt
python -m novavcs commit "First version"

echo "Version 2" >> a.txt
python -m novavcs diff a.txt
python -m novavcs log
```

---

## Purpose of This Project

NovaVCS was built to:

* Explore system-level design in Python
* Understand content-addressed storage
* Learn how snapshot-based versioning works internally
* Practice building CLI-based developer tools

This project is intended for **learning, experimentation, and interviews**, not as a production replacement for existing tools.

---

## Limitations

* No merge conflict resolution
* No remote synchronization
* No collaborative features

These are intentionally omitted to keep the core concepts focused and readable.

---

## Future Improvements

* Merge strategies
* Repository versioning
* Remote sync simulation
* Commit graph visualization
* Performance optimizations

---

## Author

**Amrutanshu Nanda**
Interested in backend systems, Python engineering, and learning by building.

---

 If you found this project useful or interesting, feel free to explore, fork, or extend it.
