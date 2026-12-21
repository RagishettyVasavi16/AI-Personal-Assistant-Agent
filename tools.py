"""Tools that the AI agent can call."""
import ast
import json
from pathlib import Path
from typing import Any

NOTES_FILE = Path(__file__).parent / "notes.json"

_ALLOWED_OPERATORS = {
    ast.Add: lambda a, b: a + b,
    ast.Sub: lambda a, b: a - b,
    ast.Mult: lambda a, b: a * b,
    ast.Div: lambda a, b: a / b,
    ast.FloorDiv: lambda a, b: a // b,
    ast.Mod: lambda a, b: a % b,
    ast.Pow: lambda a, b: a ** b,
    ast.USub: lambda a: -a,
    ast.UAdd: lambda a: +a,
}

def _safe_eval(node: ast.AST) -> float:
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_OPERATORS:
        left = _safe_eval(node.left)
        right = _safe_eval(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 10:
            raise ValueError("Exponent is too large.")
        return _ALLOWED_OPERATORS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_OPERATORS:
        return _ALLOWED_OPERATORS[type(node.op)](_safe_eval(node.operand))
    raise ValueError("Only basic arithmetic is allowed.")

def calculate(expression: str) -> dict[str, Any]:
    """Safely calculate a basic arithmetic expression.

    Args:
        expression: Arithmetic using numbers and +, -, *, /, //, %, **, and parentheses.
    """
    try:
        if len(expression) > 100:
            raise ValueError("Expression is too long.")
        tree = ast.parse(expression, mode="eval")
        result = _safe_eval(tree.body)
        return {"success": True, "expression": expression, "result": result}
    except Exception as exc:
        return {"success": False, "error": str(exc)}

def save_note(note: str) -> dict[str, Any]:
    """Save a note requested by the user to a local JSON file.

    Args:
        note: The note to save.
    """
    try:
        notes = []
        if NOTES_FILE.exists():
            notes = json.loads(NOTES_FILE.read_text(encoding="utf-8"))
        notes.append(note)
        NOTES_FILE.write_text(json.dumps(notes, indent=2, ensure_ascii=False), encoding="utf-8")
        return {"success": True, "message": "Note saved.", "total_notes": len(notes)}
    except Exception as exc:
        return {"success": False, "error": str(exc)}

def list_notes() -> dict[str, Any]:
    """Return all notes saved by the user.

    Returns:
        A dictionary containing saved notes.
    """
    try:
        if not NOTES_FILE.exists():
            return {"success": True, "notes": [], "message": "No notes saved yet."}
        notes = json.loads(NOTES_FILE.read_text(encoding="utf-8"))
        return {"success": True, "notes": notes}
    except Exception as exc:
        return {"success": False, "error": str(exc)}
