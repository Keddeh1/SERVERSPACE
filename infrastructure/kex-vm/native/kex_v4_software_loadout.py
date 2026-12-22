# SUPREMACY_OPTIMIZED: 1781397082.074934 | HASH: 6a3ece74
"""
Module: kex_v4_software_loadout
Description: Pure Software Equivalent of the v4 Spreadsheet Architecture.
Implements the exact Line Dependency, AST Routing, and KEX Crossing math
without requiring Excel at runtime, achieving perfect parity.
"""

import ast
import csv
import json
import hashlib
from pathlib import Path

# --- SINGULARITY GRID (Primitive Law 23/24) ---
# 1 is the central lock. Coordinate is address.
SINGULARITY_GRID = [
    -1, -2,  3,
     2,  1, +2,
    +3, +2, +1
]

class SoftwareLoadoutEngine:
    def __init__(self, root_matrix_path: str, source_code_path: str):
        self.root_matrix_path = Path(root_matrix_path)
        self.source_code_path = Path(source_code_path)
        
        # Internal State mirroring the v4 Workbook Sheets
        self.root_matrix = []               # Sheet 18: Root Matrix
        self.ast_objects = []               # Sheet 06: AST Object Index
        self.line_dependency_router = []    # Sheet 04: Line Dependency Router
        self.kex_crossing_table = []        # Sheet 12: KEX Crossing Table
        
        self.dashboard = {}                 # Sheet 13: Dashboard

    def load_root_matrix(self):
        """Replicates Sheet 18: Root_Matrix_Source"""
        if not self.root_matrix_path.exists():
            raise FileNotFoundError(f"Matrix CSV not found at {self.root_matrix_path}")
            
        with open(self.root_matrix_path, 'r') as f:
            reader = csv.reader(f)
            next(reader, None) # Skip headers
            for row in reader:
                try:
                    # Strip empty strings and convert to float
                    self.root_matrix.extend([float(x) for x in row[1:26] if x.strip()])
                except ValueError:
                    pass
        print(f"[*] Root Matrix Loaded: {len(self.root_matrix)} numeric weights extracted.")

    def build_line_dependency_and_ast(self):
        """Replicates Sheet 04 & 06: Line Router and AST Object Index"""
        source_code = self.source_code_path.read_text(encoding='utf-8')
        lines = source_code.splitlines()
        
        # 1. Line Dependency Router (Every line gets a Virtual Sheet ID)
        for i, line in enumerate(lines, 1):
            line_type = "code"
            if not line.strip(): line_type = "blank"
            elif line.strip().startswith("#"): line_type = "comment"
            elif '"""' in line or "'''" in line: line_type = "docstring"
            
            self.line_dependency_router.append({
                "Line_No": i,
                "Dependency_ID": f"DEP-{i:05d}",
                "Virtual_Sheet_ID": f"VSHEET-{i:05d}",
                "Line_Type": line_type,
                "Source_Hash": hashlib.sha256(line.encode()).hexdigest()[:12]
            })

        # 2. AST Object Index (Mapping Structure)
        parsed = ast.parse(source_code)
        obj_count = 1
        for node in ast.walk(parsed):
            obj_type = None
            obj_name = None
            
            if isinstance(node, ast.Import):
                obj_type = "import"
                obj_name = node.names[0].name
            elif isinstance(node, ast.ImportFrom):
                obj_type = "import_from"
                obj_name = node.module
            elif isinstance(node, ast.ClassDef):
                obj_type = "ClassDef"
                obj_name = node.name
            elif isinstance(node, ast.FunctionDef):
                obj_type = "FunctionDef"
                obj_name = node.name
            
            if obj_type:
                start_line = getattr(node, 'lineno', 0)
                self.ast_objects.append({
                    "Object_ID": f"OBJ-{obj_count:05d}",
                    "Type": obj_type,
                    "Name": obj_name,
                    "Start_Line": start_line
                })
                obj_count += 1
                
        print(f"[*] AST Parsed: {len(self.ast_objects)} objects indexed.")
        print(f"[*] Lines Routed: {len(self.line_dependency_router)} lines mapped.")

    def compute_kex_crossings(self):
        """Replicates Sheet 12 & 17: Core to Population Route (HEX^2 = KEX)"""
        # Mathematics: Matrix Weight * Singularity Grid Coord = KEX Crossing
        matrix_len = len(self.root_matrix)
        if matrix_len == 0:
            return
            
        cross_count = 1
        for obj in self.ast_objects:
            line_no = obj["Start_Line"]
            
            # Deterministic routing based on line number
            matrix_idx = line_no % matrix_len
            grid_idx = line_no % 9
            
            matrix_weight = self.root_matrix[matrix_idx]
            grid_coord = SINGULARITY_GRID[grid_idx]
            
            kex_crossing = matrix_weight * grid_coord
            
            self.kex_crossing_table.append({
                "Cross_ID": f"CROSS-{cross_count:05d}",
                "Object_ID": obj["Object_ID"],
                "Line_No": line_no,
                "Grid_Coord": grid_coord,
                "Matrix_Weight": matrix_weight,
                "KEX_Crossing_Value": kex_crossing
            })
            cross_count += 1
            
        print(f"[*] KEX Crossings Computed: {len(self.kex_crossing_table)} crossings resolved.")

    def compress_recursive_seed(self):
        """Compresses the full loadout state into a forward-locking recursive seed."""
        # Use SHA-256 over the entire crossing table to create an immutable state fingerprint
        crossing_data = json.dumps(self.kex_crossing_table, sort_keys=True).encode('utf-8')
        state_hash = hashlib.sha256(crossing_data).hexdigest()
        
        # Build the recursive seed string
        self.recursive_seed = f"KEX-SEED::V4_LOADOUT::HASH_{state_hash[:16]}::POPULATED_{len(self.kex_crossing_table)}"
        self.dashboard["Recursive_Seed"] = self.recursive_seed
        print(f"[*] Recursive Seed Compacted: {self.recursive_seed}")
        return self.recursive_seed

    def generate_full_loadout_state(self, output_path: str):
        """Replicates Sheet 13: Dashboard and writes the pure software state."""
        self.dashboard = {
            "Total_Source_Lines": len(self.line_dependency_router),
            "Total_AST_Objects": len(self.ast_objects),
            "Total_KEX_Crossings": len(self.kex_crossing_table),
            "Root_Matrix_Size": len(self.root_matrix),
            "State": "SOFTWARE_COPY_ACHIEVED"
        }
        
        self.compress_recursive_seed()
        
        full_state = {
            "Dashboard": self.dashboard,
            "Recursive_Seed": self.recursive_seed,
            "KEX_Crossing_Table": self.kex_crossing_table[:5], # Saving top 5 for preview
            "AST_Object_Index": self.ast_objects[:5],
            "Line_Dependency_Router": self.line_dependency_router[:5]
        }
        
        with open(output_path, 'w') as f:
            json.dump(full_state, f, indent=2)
            
        print(f"[+] Pure Software Loadout Saved: {output_path}")


if __name__ == "__main__":
    MATRIX_PATH = "/Users/ak/Desktop/Root Matrix - Keddeh Systems .csv"
    SOURCE_PATH = "/Users/ak/Downloads/BRAINKbyK_SYSTEMS_cleaned_repaired.py"
    OUTPUT_PATH = "/Users/ak/Desktop/KEX_APEX_SUITE/v4_software_loadout.json"
    
    engine = SoftwareLoadoutEngine(MATRIX_PATH, SOURCE_PATH)
    try:
        engine.load_root_matrix()
        engine.build_line_dependency_and_ast()
        engine.compute_kex_crossings()
        engine.generate_full_loadout_state(OUTPUT_PATH)
    except Exception as e:
        print(f"[!] Engine Error: {e}")
