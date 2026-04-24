import sys
sys.path.insert(0, r'd:\TREA\macropage')

print("Testing imports...")

try:
    from enhanced_tool import (
        get_favorites_manager, 
        get_export_manager, 
        reset_export_manager,
        render_export_buttons,
        get_data_collector
    )
    print("OK: All imports from enhanced_tool successful")
    print(f"  get_favorites_manager: {get_favorites_manager}")
    print(f"  get_export_manager: {get_export_manager}")
    print(f"  reset_export_manager: {reset_export_manager}")
    print(f"  render_export_buttons: {render_export_buttons}")
    print(f"  get_data_collector: {get_data_collector}")
except ImportError as e:
    print(f"ERROR: Import error: {e}")
    import traceback
    traceback.print_exc()
except NameError as e:
    print(f"ERROR: Name error: {e}")
    import traceback
    traceback.print_exc()

print("\nTesting main.py imports...")
try:
    import ast
    with open(r'd:\TREA\macropage\main.py', 'r', encoding='utf-8') as f:
        content = f.read()
    ast.parse(content)
    print("OK: main.py syntax is valid")
except SyntaxError as e:
    print(f"ERROR: Syntax error in main.py: {e}")

print("\nTest completed!")
