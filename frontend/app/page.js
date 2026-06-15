"use client";

import { useEffect, useState } from "react";
import "./globals.css";

// The backend API URL. Set NEXT_PUBLIC_API_URL in .env.local for production.
const API = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export default function Home() {
  const [tasks, setTasks] = useState([]);
  const [title, setTitle] = useState("");

  // Load tasks once when the page opens.
  useEffect(() => {
    loadTasks();
  }, []);

  async function loadTasks() {
    const res = await fetch(`${API}/tasks`);
    setTasks(await res.json());
  }

  async function addTask(e) {
    e.preventDefault();
    if (!title.trim()) return;
    await fetch(`${API}/tasks`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title }),
    });
    setTitle("");
    loadTasks();
  }

  async function toggleDone(task) {
    await fetch(`${API}/tasks/${task.id}`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ done: !task.done }),
    });
    loadTasks();
  }

  async function deleteTask(id) {
    await fetch(`${API}/tasks/${id}`, { method: "DELETE" });
    loadTasks();
  }

  return (
    <div className="container">
      <h1>📋 My Tasks</h1>

      <form className="add-row" onSubmit={addTask}>
        <input
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="Add a new task..."
        />
        <button type="submit">Add</button>
      </form>

      {tasks.map((task) => (
        <div className="task" key={task.id}>
          <input
            type="checkbox"
            checked={task.done}
            onChange={() => toggleDone(task)}
          />
          <span className={task.done ? "done" : ""}>{task.title}</span>
          <button className="del" onClick={() => deleteTask(task.id)}>
            Delete
          </button>
        </div>
      ))}

      {tasks.length === 0 && <p>No tasks yet. Add one above! 👆</p>}
    </div>
  );
}
