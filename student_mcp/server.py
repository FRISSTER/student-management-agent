from fastmcp import FastMCP

mcp = FastMCP("StudentManagement")

students = {}

@mcp.tool()
def add_student(student_id: str, name: str):

    students[student_id] = {
        "name": name
    }

    return f"Student {name} added successfully."

@mcp.tool()
def get_student(student_id: str):

    if student_id not in students:
        return "Student not found"

    return students[student_id]

@mcp.tool()
def update_student(student_id: str, new_name: str):

    if student_id not in students:
        return "Student not found"

    students[student_id]["name"] = new_name

    return "Student updated successfully"

@mcp.tool()
def delete_student(student_id: str):

    if student_id not in students:
        return "Student not found"

    del students[student_id]

    return f"Student {student_id} has been deleted successfully."

@mcp.tool()
def get_student_count():

    return {
        "total_students": len(students)
    }

@mcp.tool()
def list_students():

    return students

@mcp.tool()
def search_student(name: str):

    result = {}

    for sid, data in students.items():
        if name.lower() in data["name"].lower():
            result[sid] = data

    return result

if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=9000
    )
