
# Essaidib2Bot

[![License](https://img.shields.io/github/license/Essaidib2/Essaidib2Bot)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3-blue)](https://www.python.org/)
[![Pywikibot](https://img.shields.io/badge/Powered%20by-Pywikibot-green)](https://www.mediawiki.org/wiki/Manual:Pywikibot)

A collection of Python automation tools for maintaining and improving Wikimedia projects.

Essaidib2Bot is a collection of maintenance scripts developed using Python and Pywikibot, primarily for the **Standard Moroccan Tamzight Wikipedia (zgh.wikipedia)**.

The project aims to automate routine maintenance tasks, improve article quality, organize categories, and support the development of the Wikimedia community.

## Features

The project currently includes seven maintenance tools:

| # | Script | Description |
|---|---|---|
| 1 | Uncategorized | Identifies articles without categories and manages the corresponding maintenance template. |
| 2 | Unreferenced | Identifies articles with fewer than five references. |
| 3 | Stub | Identifies short articles based on their Tifinagh word count. |
| 4 | Deadend | Identifies articles with fewer than three outgoing links. |
| 5 | Orphan | Identifies articles with fewer than three incoming links. |
| 6 | Catsfixer | Replaces redirected category names with their target categories and removes missing categories. |
| 7 | Top 10 Users | Identifies and publishes the ten most active contributors over the preceding 30 days. |

Each tool has its own directory containing the Python script and a dedicated README with detailed documentation.

## Repository Structure

```text
Essaidib2Bot/
│
├── LICENSE
├── README.md
│
├── Task 1 - uncategorized/
│   ├── uncategorized.py
│   └── README.md
│
├── Task 2 - unreferenced/
│   ├── unreferenced.py
│   └── README.md
│
├── Task 3 - stub/
│   ├── stub.py
│   └── README.md
│
├── Task 4 - deadend/
│   ├── deadend.py
│   └── README.md
│
├── Task 5 - orphan/
│   ├── orphan.py
│   └── README.md
│
├── Task 6 - recategorize/
│   ├── catsfixer.py
│   └── README.md
│
└── Task 7 - top10users/
    ├── top10users.py
    └── README.md
```

## Requirements

- Python 3
- Pywikibot
- A configured Wikimedia account with the necessary editing permissions.
- Internet connection.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Essaidib2/Essaidib2Bot.git
cd Essaidib2Bot
```

### 2. Install Pywikibot

```bash
pip install pywikibot
```

### 3. Configure Pywikibot

Configure your `user-config.py` file with the appropriate Wikimedia project and bot account credentials.

**Important:** Never upload passwords, authentication tokens, or private configuration files to GitHub.

## Usage

Navigate to the directory of the script you want to execute and run it with Python.

For example:

```bash
cd "Task 1 - uncategorized"
python uncategorized.py
```

For detailed instructions and information about each tool, consult its individual `README.md` file.

## Important Notes

- These scripts perform automated edits on Wikimedia pages.
- Review the source code and test scripts before running them on a live wiki.
- Ensure that your bot account complies with Wikimedia policies and applicable bot approval requirements.
- Monitor execution logs and review edits regularly.
- Protect your credentials and configuration files.

## Contributing

Contributions, suggestions, bug reports, and improvements are welcome.

If you would like to contribute:

1. Fork this repository.
2. Create a new branch for your changes.
3. Submit your improvements through a Pull Request.
4. Provide a clear description of your changes.

## License

This project is distributed under the terms of the license specified in the [`LICENSE`](LICENSE) file included in this repository.

Please refer to that file for the complete license terms and conditions.

## Acknowledgements

Developed for Wikimedia maintenance and community support, with a focus on improving the quality and organization of the Standard Moroccan Tamazight Wikipedia.

- **Project:** Essaidib2Bot
- **Platform:** Wikimedia
- **Main project:** [Standard Moroccan Tamazight Wikipedia](https://zgh.wikipedia.org/)
- **Repository:** [Essaidib2Bot on GitHub](https://github.com/Essaidib2/Essaidib2Bot)

---

*Building tools to support free knowledge, one edit at a time.*
