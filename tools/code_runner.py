from langchain.tools import Tool
import traceback

def run_python_code(code: str) -> str:
    try:
        exec_globals = {}
        exec(code, exec_globals)
        return str(exec_globals)
    except Exception as e:
        return traceback.format_exc()

code_runner_tool = Tool(
    name="PythonRunner",
    func=run_python_code,
    description="Executes Python code snippets and returns the output."
)