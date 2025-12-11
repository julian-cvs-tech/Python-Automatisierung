"""
Systemaufgaben-Automatisierung
Funktionen zur Automatisierung von Systemwartungsaufgaben
"""

import os
import logging
from pathlib import Path
from datetime import datetime


def setup_logging(log_file="automation.log", log_level=logging.INFO):
    """
    Konfiguriert Logging für Automatisierungsaufgaben
    
    Args:
        log_file: Name der Log-Datei
        log_level: Logging-Level
    """
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)


def analyze_log_file(log_file, error_only=False):
    """
    Analysiert Log-Dateien und zeigt Statistiken
    
    Args:
        log_file: Pfad zur Log-Datei
        error_only: Nur Fehler anzeigen
    """
    log_path = Path(log_file)
    
    if not log_path.exists():
        print(f"Log-Datei {log_file} existiert nicht.")
        return
    
    error_count = 0
    warning_count = 0
    info_count = 0
    error_lines = []
    
    try:
        with open(log_path, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                line_lower = line.lower()
                
                if 'error' in line_lower or 'exception' in line_lower:
                    error_count += 1
                    error_lines.append((line_num, line.strip()))
                elif 'warning' in line_lower:
                    warning_count += 1
                elif 'info' in line_lower:
                    info_count += 1
        
        print(f"\n=== Log-Analyse: {log_file} ===\n")
        print(f"Fehler: {error_count}")
        print(f"Warnungen: {warning_count}")
        print(f"Info: {info_count}")
        print(f"Gesamt Zeilen: {line_num}")
        
        if error_only and error_lines:
            print("\n=== Fehler-Zeilen ===")
            for line_num, line in error_lines[:20]:  # Zeige max. 20 Fehler
                print(f"Zeile {line_num}: {line}")
            
    except Exception as e:
        print(f"Fehler beim Lesen der Log-Datei: {e}")


def cleanup_logs(log_directory, max_size_mb=10, keep_days=7):
    """
    Bereinigt alte oder große Log-Dateien
    
    Args:
        log_directory: Verzeichnis mit Log-Dateien
        max_size_mb: Maximale Dateigröße in MB
        keep_days: Anzahl der Tage, die Logs behalten werden sollen
    """
    from datetime import timedelta
    log_dir = Path(log_directory)
    
    if not log_dir.exists():
        print(f"Log-Verzeichnis {log_directory} existiert nicht.")
        return
    
    max_size_bytes = max_size_mb * 1024 * 1024
    cutoff_date = datetime.now() - timedelta(days=keep_days)
    cleaned = 0
    
    for log_file in log_dir.glob("*.log"):
        if log_file.is_file():
            # Prüfe Größe
            file_size = log_file.stat().st_size
            
            # Prüfe Alter
            mod_time = datetime.fromtimestamp(log_file.stat().st_mtime)
            
            should_delete = False
            
            if file_size > max_size_bytes:
                print(f"Datei zu groß ({file_size / 1024 / 1024:.2f} MB): {log_file.name}")
                should_delete = True
            
            if mod_time < cutoff_date:
                print(f"Datei zu alt: {log_file.name}")
                should_delete = True
            
            if should_delete:
                try:
                    log_file.unlink()
                    cleaned += 1
                    print(f"Gelöscht: {log_file.name}")
                except Exception as e:
                    print(f"Fehler beim Löschen: {e}")
    
    print(f"\n✓ {cleaned} Log-Dateien bereinigt")


def check_disk_space(path="."):
    """
    Überprüft verfügbaren Festplattenspeicher
    
    Args:
        path: Pfad zum Überprüfen
    """
    import shutil
    
    path = Path(path).resolve()
    
    try:
        total, used, free = shutil.disk_usage(path)
        
        total_gb = total / (1024**3)
        used_gb = used / (1024**3)
        free_gb = free / (1024**3)
        used_percent = (used / total) * 100
        
        print(f"\n=== Festplattenspeicher: {path} ===\n")
        print(f"Gesamt: {total_gb:.2f} GB")
        print(f"Verwendet: {used_gb:.2f} GB ({used_percent:.1f}%)")
        print(f"Verfügbar: {free_gb:.2f} GB")
        
        if used_percent > 90:
            print("\n⚠ Warnung: Wenig Speicherplatz verfügbar!")
        elif used_percent > 80:
            print("\n⚠ Hinweis: Speicherplatz wird knapp")
        else:
            print("\n✓ Ausreichend Speicherplatz verfügbar")
            
    except Exception as e:
        print(f"Fehler beim Überprüfen des Speichers: {e}")


def monitor_system_health():
    """
    Überwacht grundlegende Systemgesundheits-Metriken
    """
    import psutil
    import platform
    
    try:
        print("\n=== System-Status ===\n")
        
        # CPU-Auslastung
        cpu_percent = psutil.cpu_percent(interval=1)
        print(f"CPU-Auslastung: {cpu_percent}%")
        
        # RAM-Auslastung
        memory = psutil.virtual_memory()
        print(f"RAM-Auslastung: {memory.percent}% ({memory.used / (1024**3):.2f} GB / {memory.total / (1024**3):.2f} GB)")
        
        # System-Info
        print(f"\nSystem: {platform.system()} {platform.release()}")
        print(f"Prozessor: {platform.processor()}")
        
    except ImportError:
        print("psutil ist nicht installiert. Installiere mit: pip install psutil")
    except Exception as e:
        print(f"Fehler beim Abrufen der Systemdaten: {e}")

