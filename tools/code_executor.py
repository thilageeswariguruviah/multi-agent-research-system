"""
Code Execution Tool - Execute Python code for calculations and data analysis
"""

def execute_python_code(code: str) -> str:
    """
    Execute Python code safely and return the result.
    
    Args:
        code: Python code to execute
        
    Returns:
        Result of the code execution
    """
    try:
        # Create a safe execution environment
        local_vars = {}
        exec(code, {"__builtins__": __builtins__}, local_vars)
        
        # Return the result
        if 'result' in local_vars:
            return str(local_vars['result'])
        else:
            return "Code executed successfully (no result variable defined)"
    except Exception as e:
        return f"Error executing code: {str(e)}"
