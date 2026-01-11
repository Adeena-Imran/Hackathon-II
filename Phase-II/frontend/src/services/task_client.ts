"use client";

import { AuthClient } from "./auth_client";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/v1";

export class TaskClient {
  private static getHeaders() {
    const token = AuthClient.getToken();
    return {
      "Content-Type": "application/json",
      "Authorization": `Bearer ${token}`
    };
  }

  static async list() {
    const response = await fetch(`${API_URL}/tasks/`, {
      headers: this.getHeaders(),
    });
    if (!response.ok) throw new Error("Failed to fetch tasks");
    return response.json();
  }

  static async create(title: string, description?: string) {
    const response = await fetch(`${API_URL}/tasks/`, {
      method: "POST",
      headers: this.getHeaders(),
      body: JSON.stringify({ title, description }),
    });
    if (!response.ok) throw new Error("Failed to create task");
    return response.json();
  }

  static async update(id: number, completed?: boolean, title?: string, description?: string) {
    const body: Record<string, any> = {};
    if (completed !== undefined) body.completed = completed;
    if (title !== undefined) body.title = title;
    if (description !== undefined) body.description = description;

    const response = await fetch(`${API_URL}/tasks/${id}`, {
      method: "PATCH",
      headers: this.getHeaders(),
      body: JSON.stringify(body),
    });
    if (!response.ok) throw new Error("Failed to update task");
    return response.json();
  }

  static async delete(id: number) {
    const response = await fetch(`${API_URL}/tasks/${id}`, {
      method: "DELETE",
      headers: this.getHeaders(),
    });
    if (!response.ok) throw new Error("Failed to delete task");
  }
}
