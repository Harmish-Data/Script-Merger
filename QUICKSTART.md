# Quick Start Guide

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```bash
# Basic usage
python main.py /path/to/your/course/folder

# With verbose logging
python main.py /path/to/your/course/folder --verbose

# View help
python main.py --help
```

## Example
```bash
# Process the test course
python main.py Test_Course

# Expected output in each chapter folder:
# ChapterName_Master_Transcript.txt
```

## Supported File Types
- .txt (Plain text)
- .srt (SubRip subtitles - timestamps removed)
- .vtt (WebVTT subtitles - timestamps removed)
- .docx (Microsoft Word)
- .pdf (PDF documents)

## Notes
- Master transcript files are created INSIDE each chapter folder
- Files are processed in alphabetical order
- Corrupt/unreadable files are skipped with warnings logged
