import json


from collections.abc import Callable
#from unittest import result
from functions.get_files_info import schema_get_files_info,get_files_info
from functions.write_file import schema_write_file, write_file
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file


available_functions = [
    schema_get_files_info,
    schema_get_file_content,
    schema_run_python_file,
    schema_write_file,  
]

for schema in available_functions:
    print(json.dumps(schema, indent=4))

#for i, schema in enumerate(available_functions):
    #print(f"Index {i}: {type(schema).__name__}")

def call_function(tool_call, verbose: bool = False) -> dict:
    #function_name = tool_call.function.name
    #function_args = tool_call.function.arguments or "{}"
    function_name = tool_call.function.name
    try:
        function_args = json.loads(
            tool_call.function.arguments or "{}"
        )

        if not isinstance(function_args, dict):
            raise ValueError("Function arguments must be a dictionary.")

    except (json.JSONDecodeError, ValueError) as e:
        return {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": f"Error: Invalid function arguments: {e}",
        }
    
    # function_id = tool_call.function.id
    
    #if verbose:
        #print(f" - Calling function: {function_name}({function_args})")
    #else:
        #print(f" - Calling function: {function_name}")



    function_map: dict[str, Callable[..., str]] = {
        "get_file_content": get_file_content,
        "get_files_info": get_files_info,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }
    
    if function_name not in function_map:
        return {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": f"Error: Unknown function: {function_name}",
        }

    function_args["working_directory"] = "./calculator"

    print(f"Function: {function_name}")
    print(f"Arguments: {function_args}")

    try:
        result = function_map[function_name](**function_args)

    except TypeError as e:
        result = (
            f"Error: Invalid arguments for {function_name}. "
            f"{e}. Check the function schema and try again."
        )

    except (OSError, ValueError) as e:
        result = f"Error executing {function_name}: {e}"

    if verbose:
        print(f"Function: {function_name}")
        print(f"Arguments: {function_args}")
        print(f"Result: {result}")
    
    return {
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": str(result),
    }