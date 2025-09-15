from fastapi import FastAPI
from pydantic import BaseModel

# Create FastAPI app
app = FastAPI()

# Data model for Todo
class Todo(BaseModel):
    id: int
    title: str
    completed: bool = False

# In-memory storage (list)
todos = []

# Root route
@app.get("/")
def read_root():
    return {"message": "Welcome to Todo API!"}

# Create a new Todo
@app.post("/todos/")
def create_todo(todo: Todo):
    todos.append(todo)
    return {"message": "Todo added successfully!", "todo": todo}

# Get all Todos
@app.get("/todos/")
def get_todos():
    return todos

# Get single Todo by ID
@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    return {"error": "Todo not found"}

# Update Todo
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: Todo):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos[index] = updated_todo
            return {"message": "Todo updated successfully!", "todo": updated_todo}
    return {"error": "Todo not found"}

# Delete Todo
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos.pop(index)
            return {"message": "Todo deleted successfully!"}
    return {"error": "Todo not found"}

