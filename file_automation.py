"""
Dateiverwaltung-Automatisierung
Funktionen zur automatischen Organisation und Bereinigung von Dateien
"""

import os
import shutil
from pathlib import Path
from datetime import datetime, timedelta


def organize_files_by_extension(directory, target_dir=None):
    """
    Organisiert Dateien nach Erweiterung in Unterordnern
    
    Args:
        directory: Quellverzeichnis
        target_dir: Zielverzeichnis (optional, verwendet source_dir wenn nicht angegeben)
    """
    if target_dir is None:
        target_dir = directory
    
    directory = Path(directory)
    target_dir = Path(target_dir)
    
    if not directory.exists():
        print(f"Verzeichnis {directory} existiert nicht.")
        return
    
    target_dir.mkdir(exist_ok=True)
    
    # Durchsuche alle Dateien im Verzeichnis
    files_moved = 0
    for file_path in directory.iterdir():
        if file_path.is_file():
            # Erstelle Ordner nach Dateierweiterung
            extension = file_path.suffix[1:] if file_path.suffix else "keine_erweiterung"
            extension_folder = target_dir / extension
            
            extension_folder.mkdir(exist_ok=True)
            
            # Verschiebe Datei in entsprechenden Ordner
            target_file = extension_folder / file_path.name
            if not target_file.exists():
                shutil.move(str(file_path), str(target_file))
                files_moved += 1
                print(f"Verschoben: {file_path.name} -> {extension_folder}")
            else:
                print(f"Übersprungen (existiert bereits): {file_path.name}")
    
    print(f"\n✓ {files_moved} Dateien organisiert in {target_dir}")


def cleanup_old_files(directory, days=30, pattern="*"):
    """
    Löscht alte Dateien basierend auf Änderungsdatum
    
    Args:
        directory: Verzeichnis zum Durchsuchen
        days: Anzahl der Tage (Dateien älter als diese werden gelöscht)
        pattern: Dateimuster (z.B. "*.log", "*.tmp")
    """
    directory = Path(directory)
    
    if not directory.exists():
        print(f"Verzeichnis {directory} existiert nicht.")
        return
    
    cutoff_date = datetime.now() - timedelta(days=days)
    deleted_count = 0
    
    for file_path in directory.rglob(pattern):
        if file_path.is_file():
            # Prüfe Änderungsdatum
            mod_time = datetime.fromtimestamp(file_path.stat().st_mtime)
            
            if mod_time < cutoff_date:
                try:
                    file_path.unlink()
                    deleted_count += 1
                    print(f"Gelöscht: {file_path.name} (älter als {days} Tage)")
                except Exception as e:
                    print(f"Fehler beim Löschen von {file_path.name}: {e}")
    
    print(f"\n✓ {deleted_count} alte Dateien gelöscht")


def find_duplicate_files(directory):
    """
    Findet doppelte Dateien basierend auf Dateiname und Größe
    
    Args:
        directory: Verzeichnis zum Durchsuchen
    """
    directory = Path(directory)
    
    if not directory.exists():
        print(f"Verzeichnis {directory} existiert nicht.")
        return
    
    file_dict = {}
    duplicates = []
    
    # Sammle alle Dateien mit Name und Größe
    for file_path in directory.rglob("*"):
        if file_path.is_file():
            key = (file_path.name, file_path.stat().st_size)
            
            if key in file_dict:
                duplicates.append((file_dict[key], file_path))
            else:
                file_dict[key] = file_path
    
    if duplicates:
        print(f"\nGefunden: {len(duplicates)} doppelte Dateien\n")
        for original, duplicate in duplicates:
            print(f"Original: {original}")
            print(f"Duplikat: {duplicate}\n")
    else:
        print("\n✓ Keine Duplikate gefunden")
    
    return duplicates


def create_backup(source_dir, backup_dir):
    """
    Erstellt ein Backup eines Verzeichnisses
    
    Args:
        source_dir: Quellverzeichnis
        backup_dir: Backup-Verzeichnis
    """
    source_dir = Path(source_dir)
    backup_dir = Path(backup_dir)
    
    if not source_dir.exists():
        print(f"Quellverzeichnis {source_dir} existiert nicht.")
        return
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = backup_dir / f"backup_{timestamp}"
    
    try:
        shutil.copytree(source_dir, backup_path)
        print(f"✓ Backup erstellt: {backup_path}")
        return backup_path
    except Exception as e:
        print(f"Fehler beim Erstellen des Backups: {e}")
        return None

