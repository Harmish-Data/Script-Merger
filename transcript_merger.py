"""
Core logic for scanning course folders and merging transcripts.
"""

import logging
from pathlib import Path
from typing import List, Dict
from file_handlers import read_transcript_file


logger = logging.getLogger(__name__)


SUPPORTED_EXTENSIONS = {'.txt', '.srt', '.vtt', '.docx', '.pdf'}


class TranscriptMerger:
    """Handles scanning course folders and merging transcript files."""
    
    def __init__(self, master_folder: Path):
        """
        Initialize the transcript merger.
        
        Args:
            master_folder: Path to master course folder
        """
        self.master_folder = Path(master_folder)
        # Centralized folder for all master transcripts
        self.output_dir = self.master_folder / "Merged_Transcripts"
        self.stats = {
            'chapters_found': 0,
            'chapters_processed': 0,
            'files_processed': 0,
            'files_skipped': 0,
            'errors': 0
        }
    
    def ensure_output_dir(self):
        """Ensure the centralized output directory exists."""
        if not self.output_dir.exists():
            self.output_dir.mkdir(parents=True, exist_ok=True)
            logger.info(f"Created centralized output folder: {self.output_dir.name}")

    def find_chapter_folders(self) -> List[Path]:
        """
        Find all chapter folders in the master course folder.
        
        Returns:
            List of paths to chapter folders
        """
        if not self.master_folder.exists():
            logger.error(f"Master folder does not exist: {self.master_folder}")
            return []
        
        if not self.master_folder.is_dir():
            logger.error(f"Path is not a directory: {self.master_folder}")
            return []
        
        # Find all subdirectories (chapter folders), excluding our output folder
        chapter_folders = []
        for item in self.master_folder.iterdir():
            if item.is_dir() and item.name != self.output_dir.name:
                chapter_folders.append(item)
        
        # Sort alphabetically for consistent processing order
        chapter_folders.sort(key=lambda x: x.name.lower())
        
        self.stats['chapters_found'] = len(chapter_folders)
        logger.info(f"Found {len(chapter_folders)} chapter folders in {self.master_folder.name}")
        
        return chapter_folders
    
    def find_transcript_files(self, chapter_folder: Path) -> List[Path]:
        """
        Find all supported transcript files in a chapter folder.
        
        Args:
            chapter_folder: Path to chapter folder
            
        Returns:
            List of paths to transcript files, sorted alphabetically
        """
        transcript_files = []
        
        for file_path in chapter_folder.iterdir():
            if file_path.is_file() and file_path.suffix.lower() in SUPPORTED_EXTENSIONS:
                transcript_files.append(file_path)
        
        # Sort alphabetically by filename to preserve logical order
        transcript_files.sort(key=lambda x: x.name.lower())
        
        logger.info(f"Found {len(transcript_files)} transcript files in {chapter_folder.name}")
        return transcript_files
    
    def merge_chapter_transcripts(self, chapter_folder: Path) -> bool:
        """
        Merge all transcript files in a chapter folder into one master file.
        
        Args:
            chapter_folder: Path to chapter folder
            
        Returns:
            True if merge was successful, False otherwise
        """
        logger.info(f"Processing chapter: {chapter_folder.name}")
        
        # Find all transcript files
        transcript_files = self.find_transcript_files(chapter_folder)
        
        if not transcript_files:
            logger.warning(f"No transcript files found in {chapter_folder.name}")
            return False
        
        # Read and collect transcript content
        merged_content = []
        successful_files = []
        
        for file_path in transcript_files:
            logger.info(f"Reading file: {file_path.name}")
            content = read_transcript_file(file_path)
            
            if content:
                # Add file header for clarity
                separator = "=" * 80
                header = f"\n{separator}\n{file_path.name}\n{separator}\n"
                merged_content.append(header)
                merged_content.append(content)
                merged_content.append("\n")  # Add spacing between files
                
                successful_files.append(file_path.name)
                self.stats['files_processed'] += 1
            else:
                logger.warning(f"Skipped file (could not read): {file_path.name}")
                self.stats['files_skipped'] += 1
        
        if not merged_content:
            logger.error(f"No content extracted from any file in {chapter_folder.name}")
            self.stats['errors'] += 1
            return False
        
        # Ensure output directory exists before writing
        self.ensure_output_dir()
        
        # Create output filename
        chapter_name = chapter_folder.name
        safe_name = "".join(c for c in chapter_name if c.isalnum() or c in (' ', '-', '_')).strip()
        output_filename = f"{safe_name}_Master_Transcript.txt"
        output_path = self.output_dir / output_filename
        
        # Write merged content to file
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(''.join(merged_content))
            
            logger.info(f"Successfully created master transcript: {output_filename}")
            logger.info(f"  - Merged {len(successful_files)} files")
            logger.info(f"  - Saved to: {self.output_dir.name}")
            
            self.stats['chapters_processed'] += 1
            return True
            
        except Exception as e:
            logger.error(f"Failed to write master transcript for {chapter_folder.name}: {e}")
            self.stats['errors'] += 1
            return False
    
    def process_all_chapters(self) -> Dict[str, int]:
        """
        Process all chapter folders in the master course folder.
        
        Returns:
            Dictionary containing processing statistics
        """
        logger.info(f"Starting transcript merge for: {self.master_folder}")
        logger.info("=" * 80)
        
        chapter_folders = self.find_chapter_folders()
        
        if not chapter_folders:
            logger.warning("No chapter folders found to process")
            return self.stats
        
        # Process each chapter
        for chapter_folder in chapter_folders:
            self.merge_chapter_transcripts(chapter_folder)
            logger.info("-" * 80)
        
        # Log summary
        logger.info("=" * 80)
        logger.info("PROCESSING COMPLETE")
        logger.info(f"Chapters found: {self.stats['chapters_found']}")
        logger.info(f"Chapters processed: {self.stats['chapters_processed']}")
        logger.info(f"Files processed: {self.stats['files_processed']}")
        logger.info(f"Files skipped: {self.stats['files_skipped']}")
        logger.info(f"Errors: {self.stats['errors']}")
        logger.info("=" * 80)
        
        return self.stats
