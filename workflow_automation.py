"""
Workflow Automatisierung
Funktionen zur Automatisierung von IT Workflows und Datenverarbeitung
"""

import csv
import json
from pathlib import Path
from datetime import datetime
from collections import defaultdict


def process_csv_file(input_file, output_file=None, filter_func=None, transform_func=None):
    """
    Verarbeitet CSV Dateien mit optionalen Filtern und Transformationen
    
    Args:
        input_file: Eingabe CSV Datei
        output_file: Ausgabe CSV Datei (optional)
        filter_func: Funktion zum Filtern von Zeilen (optional)
        transform_func: Funktion zum Transformieren von Zeilen (optional)
    """
    input_path = Path(input_file)
    
    if not input_path.exists():
        print(f"Datei {input_file} existiert nicht.")
        return
    
    if output_file is None:
        output_file = input_path.parent / f"{input_path.stem}_processed{input_path.suffix}"
    
    output_path = Path(output_file)
    processed_count = 0
    
    try:
        with open(input_path, 'r', encoding='utf-8', newline='') as infile:
            reader = csv.DictReader(infile)
            fieldnames = reader.fieldnames
            
            with open(output_path, 'w', encoding='utf-8', newline='') as outfile:
                writer = csv.DictWriter(outfile, fieldnames=fieldnames)
                writer.writeheader()
                
                for row in reader:
                    # Filter anwenden
                    if filter_func and not filter_func(row):
                        continue
                    
                    # Transformation anwenden
                    if transform_func:
                        row = transform_func(row)
                    
                    writer.writerow(row)
                    processed_count += 1
        
        print(f"✓ {processed_count} Zeilen verarbeitet")
        print(f"✓ Ausgabe gespeichert: {output_path}")
        
    except Exception as e:
        print(f"Fehler beim Verarbeiten der CSV Datei: {e}")


def merge_csv_files(file_list, output_file, on_key=None):
    """
    Führt mehrere CSV Dateien zusammen
    
    Args:
        file_list: Liste von CSV Datei Pfaden
        output_file: Ausgabe CSV Datei
        on_key: Spaltenname für den Merge (optional)
    """
    all_rows = []
    all_fieldnames = set()
    
    for file_path in file_list:
        file_path = Path(file_path)
        
        if not file_path.exists():
            print(f"Warnung: {file_path} existiert nicht. Übersprungen.")
            continue
        
        try:
            with open(file_path, 'r', encoding='utf-8', newline='') as f:
                reader = csv.DictReader(f)
                all_fieldnames.update(reader.fieldnames or [])
                
                for row in reader:
                    all_rows.append(row)
        except Exception as e:
            print(f"Fehler beim Lesen von {file_path}: {e}")
    
    if not all_rows:
        print("Keine Daten zum Zusammenführen gefunden.")
        return
    
    output_path = Path(output_file)
    
    try:
        with open(output_path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=list(all_fieldnames))
            writer.writeheader()
            writer.writerows(all_rows)
        
        print(f"✓ {len(all_rows)} Zeilen aus {len(file_list)} Dateien zusammengeführt")
        print(f"✓ Gespeichert: {output_path}")
        
    except Exception as e:
        print(f"Fehler beim Speichern: {e}")


def generate_report(data_file, output_file="report.txt", format_type="summary"):
    """
    Generiert einen Bericht aus Daten
    
    Args:
        data_file: CSV Datei mit Daten
        output_file: Ausgabe Bericht Datei
        format_type: Berichtsformat ("summary", "detailed")
    """
    data_path = Path(data_file)
    
    if not data_path.exists():
        print(f"Datei {data_file} existiert nicht.")
        return
    
    try:
        with open(data_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            rows = list(reader)
        
        if not rows:
            print("Keine Daten gefunden.")
            return
        
        output_path = Path(output_file)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"=== Datenbericht ===\n")
            f.write(f"Generiert am: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Quelldatei: {data_file}\n")
            f.write(f"Anzahl Datensätze: {len(rows)}\n\n")
            
            if format_type == "summary":
                # Zusammenfassung
                fieldnames = reader.fieldnames
                if fieldnames:
                    f.write("Spalten:\n")
                    for field in fieldnames:
                        f.write(f"  - {field}\n")
            
            elif format_type == "detailed":
                # Detaillierter Bericht
                fieldnames = reader.fieldnames
                if fieldnames:
                    f.write("Erste 10 Datensätze:\n\n")
                    for i, row in enumerate(rows[:10], 1):
                        f.write(f"Datensatz {i}:\n")
                        for field in fieldnames:
                            f.write(f"  {field}: {row.get(field, 'N/A')}\n")
                        f.write("\n")
        
        print(f"✓ Bericht generiert: {output_path}")
        
    except Exception as e:
        print(f"Fehler beim Generieren des Berichts: {e}")


def convert_csv_to_json(csv_file, json_file=None):
    """
    Konvertiert CSV Datei zu JSON Format
    
    Args:
        csv_file: Eingabe CSV Datei
        json_file: Ausgabe JSON Datei (optional)
    """
    csv_path = Path(csv_file)
    
    if not csv_path.exists():
        print(f"Datei {csv_file} existiert nicht.")
        return
    
    if json_file is None:
        json_file = csv_path.parent / f"{csv_path.stem}.json"
    
    json_path = Path(json_file)
    
    try:
        data = []
        
        with open(csv_path, 'r', encoding='utf-8', newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                data.append(row)
        
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        print(f"✓ {len(data)} Datensätze konvertiert")
        print(f"✓ JSON gespeichert: {json_path}")
        
    except Exception as e:
        print(f"Fehler beim Konvertieren: {e}")


def batch_rename_files(directory, pattern, new_name_template="{index:03d}_{original}"):
    """
    Benennt Dateien im Batch um
    
    Args:
        directory: Verzeichnis mit Dateien
        pattern: Dateimuster (z.B. "*.txt")
        new_name_template: Template für neue Namen mit Platzhaltern {index}, {original}
    """
    directory = Path(directory)
    
    if not directory.exists():
        print(f"Verzeichnis {directory} existiert nicht.")
        return
    
    files = list(directory.glob(pattern))
    files.sort()
    
    renamed_count = 0
    
    for index, file_path in enumerate(files, 1):
        if file_path.is_file():
            original_name = file_path.stem
            extension = file_path.suffix
            
            new_name = new_name_template.format(
                index=index,
                original=original_name
            ) + extension
            
            new_path = directory / new_name
            
            if new_path != file_path:
                try:
                    file_path.rename(new_path)
                    renamed_count += 1
                    print(f"Umbenannt: {file_path.name} -> {new_name}")
                except Exception as e:
                    print(f"Fehler beim Umbenennen von {file_path.name}: {e}")
    
    print(f"\n✓ {renamed_count} Dateien umbenannt")

