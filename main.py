#!/usr/bin/env python3
"""
Course Transcript Merger - Main Entry Point

A production-ready tool for merging course transcript files into chapter-wise
master transcripts. Supports TXT, SRT, VTT, DOCX, and PDF formats.

Author: Senior Software Engineer
Version: 1.0.0
"""

import argparse
import logging
import sys
from pathlib import Path
from transcript_merger import TranscriptMerger


def setup_logging(verbose: bool = False) -> None:
    """
    Configure logging for the application.
    
    Args:
        verbose: If True, set logging level to DEBUG, otherwise INFO
    """
    log_level = logging.DEBUG if verbose else logging.INFO
    
    # Configure logging format
    log_format = '%(asctime)s - %(levelname)s - %(message)s'
    date_format = '%Y-%m-%d %H:%M:%S'
    
    logging.basicConfig(
        level=log_level,
        format=log_format,
        datefmt=date_format
    )


def validate_folder_path(path_str: str) -> Path:
    """
    Validate that the provided path exists and is a directory.
    
    Args:
        path_str: Path string to validate
        
    Returns:
        Path object if valid
        
    Raises:
        argparse.ArgumentTypeError: If path is invalid
    """
    path = Path(path_str)
    
    if not path.exists():
        raise argparse.ArgumentTypeError(f"Path does not exist: {path_str}")
    
    if not path.is_dir():
        raise argparse.ArgumentTypeError(f"Path is not a directory: {path_str}")
    
    return path


def parse_arguments() -> argparse.Namespace:
    """
    Parse command line arguments.
    
    Returns:
        Parsed arguments namespace
    """
    parser = argparse.ArgumentParser(
        description='Merge course transcript files into chapter-wise master transcripts',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s /path/to/SQL_Bootcamp
  %(prog)s  (Tool will prompt for path)
  %(prog)s "C:\\Courses\\Python Masterclass" --verbose

Supported formats:
  - Plain text (.txt)
  - SubRip subtitles (.srt)
  - WebVTT subtitles (.vtt)
  - Microsoft Word (.docx)
  - PDF documents (.pdf)

Output:
  Creates 'ChapterName_Master_Transcript.txt' in each chapter folder.
        """
    )
    
    parser.add_argument(
        'folder',
        type=str,
        nargs='?',
        help='Path to master course folder containing chapter subfolders'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose logging (DEBUG level)'
    )
    
    parser.add_argument(
        '--version',
        action='version',
        version='%(prog)s 1.1.0'
    )
    
    return parser.parse_args()


def main() -> int:
    """
    Main application entry point.
    
    Returns:
        Exit code (0 for success, 1 for failure)
    """
    # Parse command line arguments
    args = parse_arguments()
    
    # Setup logging
    setup_logging(verbose=args.verbose)
    
    logger = logging.getLogger(__name__)
    logger.info("Course Transcript Merger v1.1.0")
    
    try:
        # Get folder path either from args or user input
        folder_path_str = args.folder
        if not folder_path_str:
            print("\n--- Interactive Mode ---")
            folder_path_str = input("Please enter (or drag & drop) the master course folder path: ").strip()
            # Remove quotes if the user included them (common when dragging/copying paths)
            folder_path_str = folder_path_str.strip('"').strip("'")
            
        if not folder_path_str:
            logger.error("No folder path provided.")
            return 1
            
        # Validate the path
        try:
            folder_path = validate_folder_path(folder_path_str)
        except argparse.ArgumentTypeError as e:
            logger.error(str(e))
            return 1
            
        logger.info(f"Target folder: {folder_path}")
        
        # Initialize merger and process all chapters
        merger = TranscriptMerger(folder_path)
        stats = merger.process_all_chapters()
        
        # Determine success based on stats
        if stats['chapters_processed'] == 0:
            logger.warning("No chapters were processed successfully")
            return 1
        
        if stats['errors'] > 0:
            logger.warning(f"Completed with {stats['errors']} errors")
            return 0
        
        logger.info("All operations completed successfully!")
        # Keep window open for user to see results if in interactive mode
        if not args.folder:
            input("\nPress Enter to exit...")
        return 0
        
    except KeyboardInterrupt:
        logger.info("\nOperation cancelled by user")
        return 1
    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        return 1


if __name__ == '__main__':
    sys.exit(main())
