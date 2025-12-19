import sys
import traceback

try:
    print("Testing imports...")
    import streamlit as st
    print("✓ streamlit imported")
    
    import prediction_helper
    print("✓ prediction_helper imported")
    
    print("\nTesting main.py...")
    with open('main.py', 'r') as f:
        code = f.read()
    exec(code)
    print("✓ main.py executed successfully")
    
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    print("\nFull traceback:")
    traceback.print_exc()
