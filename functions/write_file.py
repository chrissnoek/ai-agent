import os       
from google.genai import types

def write_file(working_directory, file_path, content):
    path = os.path.join(working_directory, file_path)

    abs_path = os.path.abspath(path)
    abs_working_path = os.path.abspath(working_directory)

    if not abs_path.startswith(abs_working_path):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    target_dir = os.path.dirname(abs_path)
    if not os.path.exists(target_dir):
        os.makedirs(target_dir, exist_ok=True)

    print("opening", path)
    with open(path, "w") as f:
        f.write(content)

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file within the working directory. Creates the file if it doesn't exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)