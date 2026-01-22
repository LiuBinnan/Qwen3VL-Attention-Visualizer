"""
Module replacement utility for Qwen3-VL.

This script replaces the original transformers.models.qwen3_vl.modeling_qwen3_vl
module with a modified version using pre-import blocking technique.

Usage:
    Import this module BEFORE importing any transformers modules:
    
    import qwen3_vl_patch  # Must be first!
    from transformers import Qwen3VLForConditionalGeneration
"""

import importlib.util
import sys
import pathlib
import os


def apply_qwen3_patch():
    """
    Apply the Qwen3-VL model patch using pre-import blocking.
    
    This function:
    1. Blocks the original module from being imported
    2. Loads the modified module
    3. Registers it in sys.modules before execution
    4. Executes the module code
    
    Returns:
        The patched module object
    """
    module_name = "transformers.models.qwen3_vl.modeling_qwen3_vl"
    
    # Step 1: Check if module is already imported
    if module_name in sys.modules and sys.modules[module_name] is not None:
        # Module already imported, check if it's our patched version
        existing_mod = sys.modules[module_name]
        if hasattr(existing_mod, '__file__') and existing_mod.__file__:
            if "qwen3_vl_modeling_patch.py" in existing_mod.__file__:
                print(f"✓ Patched module already loaded from: {existing_mod.__file__}")
                return existing_mod
            else:
                print(f"⚠ Warning: Original module already imported from: {existing_mod.__file__}")
                print("  The patch may not work correctly. Import qwen3_vl_patch FIRST!")
                # Try to proceed anyway by replacing it
    
    # Step 2: Get the path to the modified module
    patch_path = pathlib.Path(__file__).with_name("qwen3_vl_modeling_patch.py")
    if not patch_path.exists():
        raise FileNotFoundError(f"Modified module not found at: {patch_path}")
    
    # Step 3: Create module spec with correct name
    spec = importlib.util.spec_from_file_location(
        module_name,
        patch_path,
    )
    
    if spec is None or spec.loader is None:
        raise ImportError(f"Failed to create module spec from: {patch_path}")
    
    # Step 4: Create module object
    patched_mod = importlib.util.module_from_spec(spec)
    
    # Step 5: CRITICAL - Register module in sys.modules BEFORE exec_module
    # This prevents the original module from being imported when the modified
    # module tries to import from transformers
    sys.modules[module_name] = patched_mod
    
    try:
        # Step 6: Execute the module code
        # Now when it does "from transformers.models.qwen3_vl.modeling_qwen3_vl import X",
        # it will find the patched_mod we just registered
        spec.loader.exec_module(patched_mod)
        
        print(f"✓ Successfully replaced {module_name}")
        print(f"  Loaded from: {patch_path}")
        
        # Verify some key classes exist
        key_classes = ["Qwen3VLModel", "Qwen3VLForConditionalGeneration", 
                      "Qwen3VLModelOutputWithPast", "Qwen3VLVisionModel"]
        found_classes = [cls for cls in key_classes if hasattr(patched_mod, cls)]
        print(f"  Found {len(found_classes)}/{len(key_classes)} key classes")
        
        return patched_mod
        
    except Exception as e:
        # If execution fails, remove from sys.modules to avoid inconsistent state
        if module_name in sys.modules:
            del sys.modules[module_name]
        print(f"✗ Failed to load modified module: {e}")
        raise


# Apply the patch immediately when this module is imported
patched_module = apply_qwen3_patch()


# Convenience: Export commonly used classes at module level
# This allows: from qwen3_vl_patch import Qwen3VLModel
_exported_names = [
    "Qwen3VLModel",
    "Qwen3VLForConditionalGeneration", 
    "Qwen3VLModelOutputWithPast",
    "Qwen3VLVisionModel",
    "Qwen3VLTextModel",
    "Qwen3VLPreTrainedModel",
]

if patched_module:
    for name in _exported_names:
        if hasattr(patched_module, name):
            globals()[name] = getattr(patched_module, name)


__all__ = ["apply_qwen3_patch", "patched_module"] + _exported_names
