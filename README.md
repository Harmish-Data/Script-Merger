# Course Transcript Merger

A production-ready Python tool that merges transcript files from structured course folders into chapter-wise master transcripts for personal notes.

## Features

✅ **Multiple Format Support**: TXT, SRT, VTT, DOCX, PDF  
✅ **Smart Parsing**: Automatically removes timestamps and numbering from subtitle files  
✅ **Offline Operation**: Runs completely locally with no internet required  
✅ **Cross-Platform**: Works on Windows, macOS, and Linux  
✅ **Safe Error Handling**: Skips corrupt files and logs warnings  
✅ **Clean Output**: Well-formatted, readable transcript files  
✅ **Comprehensive Logging**: Track processed and skipped files  

## Installation

### Prerequisites
- Python 3.10 or higher

### Setup

1. **Clone or download this project**

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

That's it! The tool is ready to use.

## Usage

### Basic Command

```bash
python main.py /path/to/course/folder
```

### Examples

**Windows**:
```bash
python main.py "C:\Users\YourName\Courses\SQL_Bootcamp"
```

**macOS/Linux**:
```bash
python main.py ~/Documents/Courses/Python_Masterclass
```

**With verbose logging**:
```bash
python main.py /path/to/course --verbose
```

### Expected Folder Structure

```
SQL_Bootcamp/
 ├── Chapter 01 - Introduction/
 │   ├── video1.txt
 │   ├── video2.srt
 │   └── video3.docx
 ├── Chapter 02 - Basics/
 │   ├── video1.txt
 │   ├── video2.pdf
 │   └── video3.vtt
 └── Chapter 03 - Advanced/
     ├── lecture1.srt
     └── lecture2.txt
```

### Output

The tool creates a master transcript file in **each chapter folder**:

```
Chapter 01 - Introduction/
 ├── video1.txt
 ├── video2.srt
 ├── video3.docx
 └── Chapter 01 - Introduction_Master_Transcript.txt  ← Generated
```

### Master Transcript Format

```
================================================================================
video1.txt
================================================================================
[Content from video1.txt]

================================================================================
video2.srt
================================================================================
[Clean content from video2.srt, timestamps removed]

================================================================================
video3.docx
================================================================================
[Content from video3.docx]
```

## Supported File Formats

| Format | Extension | Processing |
|--------|-----------|------------|
| Plain Text | `.txt` | Direct read |
| SubRip Subtitles | `.srt` | Timestamps and numbering removed |
| WebVTT Subtitles | `.vtt` | Timestamps and metadata removed |
| Microsoft Word | `.docx` | Extract all paragraph text |
| PDF Documents | `.pdf` | Extract text from all pages |

## Command Line Options

```
positional arguments:
  folder              Path to master course folder containing chapter subfolders

optional arguments:
  -h, --help          Show help message and exit
  -v, --verbose       Enable verbose logging (DEBUG level)
  --version           Show program version number and exit
```

## Error Handling

The tool is designed to be resilient:

- **Corrupt files**: Skipped with warning logged
- **Unsupported formats**: Ignored automatically
- **Encoding issues**: Attempts UTF-8, falls back to Latin-1
- **Missing dependencies**: Clear error messages
- **Invalid paths**: Validated before processing

## Logging

Standard output includes:
- Files being processed
- Successfully created master transcripts
- Skipped files with reasons
- Final statistics summary

Example log output:
```
2026-02-16 22:30:15 - INFO - Course Transcript Merger v1.0.0
2026-02-16 22:30:15 - INFO - Target folder: C:\Courses\SQL_Bootcamp
2026-02-16 22:30:15 - INFO - Found 3 chapter folders
2026-02-16 22:30:15 - INFO - Processing chapter: Chapter 01 - Introduction
2026-02-16 22:30:15 - INFO - Reading file: video1.txt
2026-02-16 22:30:15 - INFO - Successfully read TXT file: video1.txt
2026-02-16 22:30:16 - INFO - Successfully created master transcript: Chapter 01 - Introduction_Master_Transcript.txt
2026-02-16 22:30:18 - INFO - PROCESSING COMPLETE
2026-02-16 22:30:18 - INFO - Chapters found: 3
2026-02-16 22:30:18 - INFO - Chapters processed: 3
2026-02-16 22:30:18 - INFO - Files processed: 12
2026-02-16 22:30:18 - INFO - Files skipped: 1
```

## Project Structure

```
Script Merger/
 ├── main.py                  # CLI entry point
 ├── transcript_merger.py     # Core merger logic
 ├── file_handlers.py         # Format-specific readers
 ├── requirements.txt         # Python dependencies
 └── README.md               # This file
```

## Module Overview

### `main.py`
- CLI argument parsing
- Logging configuration
- Application entry point
- Error handling and exit codes

### `transcript_merger.py`
- Chapter folder scanning
- Transcript file discovery
- Content merging logic
- Statistics tracking

### `file_handlers.py`
- TXT reader
- SRT parser (removes timestamps)
- VTT parser (removes timestamps)
- DOCX text extractor
- PDF text extractor

## Dependencies

- **PyPDF2**: PDF text extraction
- **python-docx**: Microsoft Word document processing

Both are lightweight, pure-Python libraries with no external dependencies.

## Troubleshooting

### "Module not found" error
```bash
# Make sure dependencies are installed
pip install -r requirements.txt
```

### "Path does not exist" error
- Verify the folder path is correct
- Use quotes around paths with spaces
- Use absolute paths for clarity

### PDF extraction returns garbled text
- Some PDFs use scanned images instead of text
- OCR is not supported by this tool
- Try converting to text externally first

### DOCX file skipped
- Ensure python-docx is installed
- File might be corrupted - try opening in Word

## License

This is a production-ready tool created for personal and educational use.

## Version History

- **1.0.0** (2026-02-16): Initial release
  - Support for TXT, SRT, VTT, DOCX, PDF
  - Cross-platform compatibility
  - Comprehensive error handling
  - CLI interface with logging
