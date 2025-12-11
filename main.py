"""
Python Automatisierung - Hauptprogramm
Skripte zur Automatisierung von Systemaufgaben und Workflows
"""

import os
import sys
from pathlib import Path

# Importiere Automatisierungsmodule
from file_automation import (
    organize_files_by_extension,
    cleanup_old_files,
    find_duplicate_files,
    create_backup
)
from system_automation import (
    setup_logging,
    analyze_log_file,
    cleanup_logs,
    check_disk_space,
    monitor_system_health
)
from workflow_automation import (
    process_csv_file,
    merge_csv_files,
    generate_report,
    convert_csv_to_json,
    batch_rename_files
)


def print_menu():
    """Zeigt das Hauptmenü an"""
    print("\n" + "="*60)
    print("Python Automatisierung - Hauptmenü")
    print("="*60)
    print("\n[1] Dateiverwaltung")
    print("    - Dateien nach Erweiterung organisieren")
    print("    - Alte Dateien bereinigen")
    print("    - Doppelte Dateien finden")
    print("    - Backup erstellen")
    
    print("\n[2] Systemaufgaben")
    print("    - Log-Dateien analysieren")
    print("    - Log-Dateien bereinigen")
    print("    - Festplattenspeicher überprüfen")
    print("    - System-Status überwachen")
    
    print("\n[3] Workflow-Automatisierung")
    print("    - CSV-Dateien verarbeiten")
    print("    - CSV-Dateien zusammenführen")
    print("    - Bericht generieren")
    print("    - CSV zu JSON konvertieren")
    print("    - Dateien im Batch umbenennen")
    
    print("\n[0] Beenden")
    print("="*60)


def menu_dateiverwaltung():
    """Menü für Dateiverwaltung"""
    while True:
        print("\n--- Dateiverwaltung ---")
        print("[1] Dateien nach Erweiterung organisieren")
        print("[2] Alte Dateien bereinigen")
        print("[3] Doppelte Dateien finden")
        print("[4] Backup erstellen")
        print("[0] Zurück zum Hauptmenü")
        
        choice = input("\nAuswahl: ").strip()
        
        if choice == "1":
            directory = input("Verzeichnis (Pfad): ").strip()
            if directory:
                organize_files_by_extension(directory)
        
        elif choice == "2":
            directory = input("Verzeichnis (Pfad): ").strip()
            days = input("Tage (Standard: 30): ").strip()
            days = int(days) if days.isdigit() else 30
            if directory:
                cleanup_old_files(directory, days)
        
        elif choice == "3":
            directory = input("Verzeichnis (Pfad): ").strip()
            if directory:
                find_duplicate_files(directory)
        
        elif choice == "4":
            source = input("Quellverzeichnis: ").strip()
            backup = input("Backup-Verzeichnis: ").strip()
            if source and backup:
                Path(backup).mkdir(parents=True, exist_ok=True)
                create_backup(source, backup)
        
        elif choice == "0":
            break


def menu_systemaufgaben():
    """Menü für Systemaufgaben"""
    while True:
        print("\n--- Systemaufgaben ---")
        print("[1] Log-Dateien analysieren")
        print("[2] Log-Dateien bereinigen")
        print("[3] Festplattenspeicher überprüfen")
        print("[4] System-Status überwachen")
        print("[0] Zurück zum Hauptmenü")
        
        choice = input("\nAuswahl: ").strip()
        
        if choice == "1":
            log_file = input("Log-Datei (Pfad): ").strip()
            error_only = input("Nur Fehler anzeigen? (j/n): ").strip().lower() == "j"
            if log_file:
                analyze_log_file(log_file, error_only)
        
        elif choice == "2":
            log_dir = input("Log-Verzeichnis: ").strip()
            max_size = input("Max. Größe in MB (Standard: 10): ").strip()
            max_size = int(max_size) if max_size.isdigit() else 10
            keep_days = input("Tage behalten (Standard: 7): ").strip()
            keep_days = int(keep_days) if keep_days.isdigit() else 7
            if log_dir:
                cleanup_logs(log_dir, max_size, keep_days)
        
        elif choice == "3":
            path = input("Pfad zum Überprüfen (Standard: aktuelles Verzeichnis): ").strip()
            check_disk_space(path if path else ".")
        
        elif choice == "4":
            monitor_system_health()
        
        elif choice == "0":
            break


def menu_workflow():
    """Menü für Workflow-Automatisierung"""
    while True:
        print("\n--- Workflow-Automatisierung ---")
        print("[1] CSV-Datei verarbeiten")
        print("[2] CSV-Dateien zusammenführen")
        print("[3] Bericht generieren")
        print("[4] CSV zu JSON konvertieren")
        print("[5] Dateien im Batch umbenennen")
        print("[0] Zurück zum Hauptmenü")
        
        choice = input("\nAuswahl: ").strip()
        
        if choice == "1":
            csv_file = input("CSV-Datei: ").strip()
            output_file = input("Ausgabe-Datei (optional): ").strip() or None
            if csv_file:
                process_csv_file(csv_file, output_file)
        
        elif choice == "2":
            files_input = input("CSV-Dateien (kommagetrennt): ").strip()
            files = [f.strip() for f in files_input.split(",") if f.strip()]
            output = input("Ausgabe-Datei: ").strip()
            if files and output:
                merge_csv_files(files, output)
        
        elif choice == "3":
            data_file = input("Daten-Datei (CSV): ").strip()
            output = input("Ausgabe-Bericht (Standard: report.txt): ").strip() or "report.txt"
            if data_file:
                generate_report(data_file, output)
        
        elif choice == "4":
            csv_file = input("CSV-Datei: ").strip()
            json_file = input("JSON-Datei (optional): ").strip() or None
            if csv_file:
                convert_csv_to_json(csv_file, json_file)
        
        elif choice == "5":
            directory = input("Verzeichnis: ").strip()
            pattern = input("Dateimuster (z.B. *.txt): ").strip()
            if directory and pattern:
                batch_rename_files(directory, pattern)
        
        elif choice == "0":
            break


def main():
    """Hauptfunktion"""
    # Logging initialisieren
    logger = setup_logging()
    logger.info("Python Automatisierung gestartet")
    
    print("\n" + "="*60)
    print("Willkommen bei Python Automatisierung")
    print("Skripte zur Automatisierung von Systemaufgaben und Workflows")
    print("="*60)
    
    while True:
        print_menu()
        choice = input("\nAuswahl: ").strip()
        
        if choice == "1":
            menu_dateiverwaltung()
        elif choice == "2":
            menu_systemaufgaben()
        elif choice == "3":
            menu_workflow()
        elif choice == "0":
            print("\nAuf Wiedersehen!")
            logger.info("Python Automatisierung beendet")
            break
        else:
            print("\nUngültige Auswahl. Bitte erneut versuchen.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgramm durch Benutzer beendet.")
        sys.exit(0)
    except Exception as e:
        print(f"\nFehler: {e}")
        sys.exit(1)

