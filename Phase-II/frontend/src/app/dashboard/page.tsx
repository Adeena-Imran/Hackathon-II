"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { AuthClient } from "@/services/auth_client";
import { TaskClient } from "@/services/task_client";
import FloatingChatbot from "@/components/FloatingChatbot";

interface Task {
  id: number;
  title: string;
  description: string | null;
  completed: boolean;
  user_id: string;
  created_at?: string;
}

// Inline SVG Icons components for better reusability
const IconAdd = () => (
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <path strokeLinecap="round" strokeLinejoin="round" d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
  </svg>
);

const IconView = () => (
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <path strokeLinecap="round" strokeLinejoin="round" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
    <path strokeLinecap="round" strokeLinejoin="round" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z" />
  </svg>
);

const IconEdit = () => (
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <path strokeLinecap="round" strokeLinejoin="round" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
  </svg>
);

const IconDelete = () => (
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <path strokeLinecap="round" strokeLinejoin="round" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
  </svg>
);

const IconCheck = () => (
  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="3">
    <path strokeLinecap="round" strokeLinejoin="round" d="M5 13l4 4L19 7" />
  </svg>
);

const IconClose = () => (
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <path strokeLinecap="round" strokeLinejoin="round" d="M6 18L18 6M6 6l12 12" />
  </svg>
);

const IconLogout = () => (
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <path strokeLinecap="round" strokeLinejoin="round" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1" />
  </svg>
);

const IconTask = () => (
  <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <path strokeLinecap="round" strokeLinejoin="round" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
  </svg>
);

export default function DashboardPage() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [newTitle, setNewTitle] = useState("");
  const [newDescription, setNewDescription] = useState("");
  const [loading, setLoading] = useState(true);
  const [showAddForm, setShowAddForm] = useState(false);
  const [editingTask, setEditingTask] = useState<Task | null>(null);
  const [viewingTask, setViewingTask] = useState<Task | null>(null);
  const [editTitle, setEditTitle] = useState("");
  const [editDescription, setEditDescription] = useState("");
  const [userName, setUserName] = useState("");
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  useEffect(() => {
    if (!AuthClient.isAuthenticated()) {
      window.location.href = "/login";
      return;
    }
    loadTasks();
    loadUserInfo();
  }, []);

  const loadUserInfo = () => {
    const user = AuthClient.getUser();
    if (user) {
      setUserName(user.name || user.email || "User");
    }
  };

  const loadTasks = async () => {
    try {
      const data = await TaskClient.list();
      setTasks(data);
    } catch (error) {
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  const handleCreate = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newTitle.trim()) return;
    try {
      await TaskClient.create(newTitle, newDescription || undefined);
      setNewTitle("");
      setNewDescription("");
      setShowAddForm(false);
      loadTasks();
    } catch (error) {
      console.error(error);
    }
  };

  const handleToggle = async (id: number) => {
    const task = tasks.find((t) => t.id === id);
    if (!task) return;
    try {
      await TaskClient.update(id, !task.completed);
      loadTasks();
    } catch (error) {
      console.error(error);
    }
  };

  const handleDelete = async (id: number) => {
    if (!confirm("Are you sure you want to delete this task?")) return;
    try {
      await TaskClient.delete(id);
      loadTasks();
    } catch (error) {
      console.error(error);
    }
  };

  const startEdit = (task: Task) => {
    setEditingTask(task);
    setEditTitle(task.title);
    setEditDescription(task.description || "");
  };

  const saveEdit = async () => {
    if (!editingTask || !editTitle.trim()) return;
    try {
      await TaskClient.update(editingTask.id, undefined, editTitle, editDescription || undefined);
      setEditingTask(null);
      setEditTitle("");
      setEditDescription("");
      loadTasks();
    } catch (error) {
      console.error(error);
    }
  };

  const cancelEdit = () => {
    setEditingTask(null);
    setEditTitle("");
    setEditDescription("");
  };

  const handleLogout = () => {
    AuthClient.logout();
  };

  const pendingTasks = tasks.filter((t) => !t.completed);
  const completedTasks = tasks.filter((t) => t.completed);

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gray-50" style={{ minHeight: "100vh", display: "flex", alignItems: "center", justifyContent: "center", background: "#f9fafb" }}>
        <div style={{ textAlign: "center" }}>
          <div style={{ display: "inline-block", width: "48px", height: "48px", borderRadius: "50%", border: "4px solid #e5e7eb", borderTopColor: "#7c3aed", animation: "spin 1s linear infinite" }}></div>
          <p style={{ marginTop: "1rem", color: "#6b7280", fontWeight: "500" }}>Loading your tasks...</p>
        </div>
        <style>{`@keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }`}</style>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50" style={{ minHeight: "100vh", background: "#f9fafb" }}>
      {/* Navigation */}
      <nav style={{ background: "white", borderBottom: "1px solid #e5e7eb", position: "sticky", top: 0, zIndex: 10 }}>
        <div style={{ maxWidth: "1280px", margin: "0 auto", padding: "0 1.5rem" }}>
          <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", height: "64px" }}>
            {/* Logo */}
            <Link href="/" style={{ display: "flex", alignItems: "center", gap: "0.5rem" }}>
              <div style={{ width: "32px", height: "32px", borderRadius: "8px", background: "linear-gradient(135deg, #7c3aed, #8b5cf6)", display: "flex", alignItems: "center", justifyContent: "center" }}>
                <span style={{ color: "white", fontWeight: "700", fontSize: "0.875rem" }}>TF</span>
              </div>
              <span style={{ fontSize: "1.25rem", fontWeight: "700", color: "#111827" }}>TaskFlow</span>
            </Link>

            {/* Desktop Navigation */}
            <div style={{ display: "flex", alignItems: "center", gap: "1rem" }} className="desktop-menu">
              <Link href="/about" style={{ padding: "0.5rem 0.75rem", borderRadius: "8px", fontSize: "0.875rem", fontWeight: "500", color: "#6b7280", textDecoration: "none" }}>
                About
              </Link>
              <div style={{ display: "flex", alignItems: "center", gap: "0.75rem", paddingLeft: "1rem", borderLeft: "1px solid #e5e7eb" }}>
                <div style={{ display: "flex", alignItems: "center", gap: "0.5rem" }}>
                  <div style={{ width: "32px", height: "32px", borderRadius: "50%", background: "linear-gradient(135deg, #7c3aed, #8b5cf6)", display: "flex", alignItems: "center", justifyContent: "center" }}>
                    <span style={{ color: "white", fontSize: "0.875rem", fontWeight: "500" }}>
                      {userName.charAt(0).toUpperCase()}
                    </span>
                  </div>
                  <span style={{ color: "#374151", fontWeight: "500", fontSize: "0.875rem" }}>{userName}</span>
                </div>
                <button
                  onClick={handleLogout}
                  style={{ padding: "0.5rem", color: "#6b7280", borderRadius: "8px", cursor: "pointer", border: "none", background: "transparent" }}
                  title="Logout"
                >
                  <IconLogout />
                </button>
              </div>
            </div>

            {/* Mobile Menu Button */}
            <button
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              style={{ display: "none", padding: "0.5rem", borderRadius: "8px", color: "#6b7280" }}
              className="mobile-menu-btn"
            >
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                {mobileMenuOpen ? (
                  <path strokeLinecap="round" strokeLinejoin="round" d="M6 18L18 6M6 6l12 12" />
                ) : (
                  <path strokeLinecap="round" strokeLinejoin="round" d="M4 6h16M4 12h16M4 18h16" />
                )}
              </svg>
            </button>
          </div>

          {/* Mobile Navigation */}
          {mobileMenuOpen && (
            <div style={{ padding: "1rem 0", borderTop: "1px solid #f3f4f6" }} className="mobile-menu">
              <div style={{ display: "flex", alignItems: "center", gap: "0.75rem", padding: "0.5rem", marginBottom: "1rem" }}>
                <div style={{ width: "40px", height: "40px", borderRadius: "50%", background: "linear-gradient(135deg, #7c3aed, #8b5cf6)", display: "flex", alignItems: "center", justifyContent: "center" }}>
                  <span style={{ color: "white", fontWeight: "500" }}>{userName.charAt(0).toUpperCase()}</span>
                </div>
                <div>
                  <p style={{ fontWeight: "500", color: "#111827", margin: 0 }}>{userName}</p>
                  <p style={{ fontSize: "0.875rem", color: "#6b7280", margin: 0 }}>Logged in</p>
                </div>
              </div>
              <div style={{ borderTop: "1px solid #f3f4f6", paddingTop: "0.75rem" }}>
                <Link href="/about" style={{ display: "block", padding: "0.5rem", color: "#6b7280", textDecoration: "none", fontSize: "0.875rem" }}>
                  About
                </Link>
                <button
                  onClick={handleLogout}
                  style={{ width: "100%", textAlign: "left", padding: "0.5rem", color: "#dc2626", background: "transparent", border: "none", display: "flex", alignItems: "center", gap: "0.5rem", fontSize: "0.875rem" }}
                >
                  <IconLogout />
                  Logout
                </button>
              </div>
            </div>
          )}
        </div>
      </nav>

      {/* Main Content */}
      <main style={{ maxWidth: "1280px", margin: "0 auto", padding: "2rem 1.5rem" }}>
        {/* Header */}
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "2rem", flexWrap: "wrap", gap: "1rem" }}>
          <div>
            <h1 style={{ fontSize: "1.875rem", fontWeight: "700", color: "#111827", marginBottom: "0.25rem" }}>Your Tasks</h1>
            <p style={{ color: "#6b7280" }}>
              <span style={{ color: "#d97706", fontWeight: "500" }}>{pendingTasks.length}</span> pending
              <span style={{ margin: "0 0.5rem" }}>·</span>
              <span style={{ color: "#16a34a", fontWeight: "500" }}>{completedTasks.length}</span> completed
            </p>
          </div>
          <button
            onClick={() => setShowAddForm(true)}
            style={{
              display: "inline-flex", alignItems: "center", gap: "0.5rem",
              padding: "0.625rem 1.25rem", background: "#7c3aed", color: "white",
              borderRadius: "8px", fontWeight: "500", border: "none", cursor: "pointer",
              boxShadow: "0 2px 4px rgba(124, 58, 237, 0.3)"
            }}
          >
            <IconAdd />
            Add Task
          </button>
        </div>

        {/* Add Task Form */}
        {showAddForm && (
          <div style={{ background: "white", borderRadius: "12px", boxShadow: "0 4px 6px -1px rgba(0, 0, 0, 0.1)", marginBottom: "2rem", overflow: "hidden" }}>
            <div style={{ padding: "1.5rem" }}>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "1rem" }}>
                <h2 style={{ fontSize: "1.125rem", fontWeight: "600", color: "#111827" }}>Add New Task</h2>
                <button
                  onClick={() => {
                    setShowAddForm(false);
                    setNewTitle("");
                    setNewDescription("");
                  }}
                  style={{ color: "#9ca3af", background: "transparent", border: "none", cursor: "pointer" }}
                >
                  <IconClose />
                </button>
              </div>
              <form onSubmit={handleCreate}>
                <div style={{ marginBottom: "1rem" }}>
                  <label style={{ display: "block", fontSize: "0.875rem", fontWeight: "500", color: "#374151", marginBottom: "0.375rem" }}>
                    Title <span style={{ color: "#ef4444" }}>*</span>
                  </label>
                  <input
                    type="text"
                    value={newTitle}
                    onChange={(e) => setNewTitle(e.target.value)}
                    placeholder="What needs to be done?"
                    style={{ width: "100%", padding: "0.75rem 1rem", borderRadius: "8px", border: "1px solid #d1d5db", fontSize: "0.875rem" }}
                    autoFocus
                    required
                  />
                </div>
                <div style={{ marginBottom: "1.5rem" }}>
                  <label style={{ display: "block", fontSize: "0.875rem", fontWeight: "500", color: "#374151", marginBottom: "0.375rem" }}>
                    Description (optional)
                  </label>
                  <textarea
                    value={newDescription}
                    onChange={(e) => setNewDescription(e.target.value)}
                    placeholder="Add more details..."
                    rows={3}
                    style={{ width: "100%", padding: "0.75rem 1rem", borderRadius: "8px", border: "1px solid #d1d5db", fontSize: "0.875rem", resize: "none" }}
                  />
                </div>
                <div style={{ display: "flex", gap: "0.75rem" }}>
                  <button type="submit" style={{ display: "inline-flex", alignItems: "center", gap: "0.5rem", padding: "0.625rem 1.25rem", background: "#7c3aed", color: "white", borderRadius: "8px", fontWeight: "500", border: "none", cursor: "pointer" }}>
                    <IconAdd />
                    Add Task
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      setShowAddForm(false);
                      setNewTitle("");
                      setNewDescription("");
                    }}
                    style={{ padding: "0.625rem 1.25rem", background: "white", color: "#374151", border: "1px solid #d1d5db", borderRadius: "8px", fontWeight: "500", cursor: "pointer" }}
                  >
                    Cancel
                  </button>
                </div>
              </form>
            </div>
          </div>
        )}

        {/* Edit Modal */}
        {editingTask && (
          <div style={{ position: "fixed", inset: 0, background: "rgba(0, 0, 0, 0.5)", display: "flex", alignItems: "center", justifyContent: "center", zIndex: 50, padding: "1rem" }}>
            <div style={{ background: "white", borderRadius: "16px", padding: "1.5rem", width: "100%", maxWidth: "28rem", boxShadow: "0 20px 25px -5px rgba(0, 0, 0, 0.1)" }}>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "1rem" }}>
                <h2 style={{ fontSize: "1.125rem", fontWeight: "600", color: "#111827" }}>Edit Task</h2>
                <button
                  onClick={cancelEdit}
                  style={{ color: "#9ca3af", background: "transparent", border: "none", cursor: "pointer" }}
                >
                  <IconClose />
                </button>
              </div>
              <div style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
                <div>
                  <label style={{ display: "block", fontSize: "0.875rem", fontWeight: "500", color: "#374151", marginBottom: "0.375rem" }}>
                    Title <span style={{ color: "#ef4444" }}>*</span>
                  </label>
                  <input
                    type="text"
                    value={editTitle}
                    onChange={(e) => setEditTitle(e.target.value)}
                    style={{ width: "100%", padding: "0.75rem 1rem", borderRadius: "8px", border: "1px solid #d1d5db", fontSize: "0.875rem" }}
                    autoFocus
                    required
                  />
                </div>
                <div>
                  <label style={{ display: "block", fontSize: "0.875rem", fontWeight: "500", color: "#374151", marginBottom: "0.375rem" }}>
                    Description (optional)
                  </label>
                  <textarea
                    value={editDescription}
                    onChange={(e) => setEditDescription(e.target.value)}
                    rows={3}
                    style={{ width: "100%", padding: "0.75rem 1rem", borderRadius: "8px", border: "1px solid #d1d5db", fontSize: "0.875rem", resize: "none" }}
                  />
                </div>
                <div style={{ display: "flex", gap: "0.75rem", marginTop: "0.5rem" }}>
                  <button onClick={saveEdit} style={{ flex: 1, padding: "0.625rem 1.25rem", background: "#7c3aed", color: "white", borderRadius: "8px", fontWeight: "500", border: "none", cursor: "pointer" }}>
                    Save Changes
                  </button>
                  <button onClick={cancelEdit} style={{ padding: "0.625rem 1.25rem", background: "white", color: "#374151", border: "1px solid #d1d5db", borderRadius: "8px", fontWeight: "500", cursor: "pointer" }}>
                    Cancel
                  </button>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* View Modal */}
        {viewingTask && (
          <div style={{ position: "fixed", inset: 0, background: "rgba(0, 0, 0, 0.5)", display: "flex", alignItems: "center", justifyContent: "center", zIndex: 50, padding: "1rem" }}>
            <div style={{ background: "white", borderRadius: "16px", padding: "1.5rem", width: "100%", maxWidth: "28rem", boxShadow: "0 20px 25px -5px rgba(0, 0, 0, 0.1)" }}>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", marginBottom: "1rem" }}>
                <div style={{ display: "flex", alignItems: "center", gap: "0.75rem" }}>
                  <div style={{ width: "12px", height: "12px", borderRadius: "50%", background: viewingTask.completed ? "#22c55e" : "#f59e0b" }}></div>
                  <h2 style={{ fontSize: "1.125rem", fontWeight: "600", color: "#111827" }}>Task Details</h2>
                </div>
                <button
                  onClick={() => setViewingTask(null)}
                  style={{ color: "#9ca3af", background: "transparent", border: "none", cursor: "pointer" }}
                >
                  <IconClose />
                </button>
              </div>
              <div style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
                <div>
                  <label style={{ display: "block", fontSize: "0.875rem", fontWeight: "500", color: "#6b7280", marginBottom: "0.25rem" }}>Title</label>
                  <p style={{ fontSize: "1.125rem", color: "#111827" }}>{viewingTask.title}</p>
                </div>
                <div>
                  <label style={{ display: "block", fontSize: "0.875rem", fontWeight: "500", color: "#6b7280", marginBottom: "0.25rem" }}>Description</label>
                  <p style={{ color: "#4b5563" }}>{viewingTask.description || "No description provided"}</p>
                </div>
                <div>
                  <label style={{ display: "block", fontSize: "0.875rem", fontWeight: "500", color: "#6b7280", marginBottom: "0.25rem" }}>Status</label>
                  <span style={{
                    display: "inline-flex", padding: "0.25rem 0.75rem", borderRadius: "9999px", fontSize: "0.75rem", fontWeight: "500",
                    background: viewingTask.completed ? "#dcfce7" : "#fef3c7",
                    color: viewingTask.completed ? "#166534" : "#92400e"
                  }}>
                    {viewingTask.completed ? "Completed" : "Pending"}
                  </span>
                </div>
              </div>
              <button
                onClick={() => setViewingTask(null)}
                style={{ width: "100%", marginTop: "1.5rem", padding: "0.625rem 1.25rem", background: "white", color: "#374151", border: "1px solid #d1d5db", borderRadius: "8px", fontWeight: "500", cursor: "pointer" }}
              >
                Close
              </button>
            </div>
          </div>
        )}

        {/* Pending Tasks */}
        {pendingTasks.length > 0 && (
          <div style={{ marginBottom: "2rem" }}>
            <h2 style={{ fontSize: "1.125rem", fontWeight: "600", color: "#374151", marginBottom: "1rem", display: "flex", alignItems: "center", gap: "0.5rem" }}>
              <span style={{ width: "12px", height: "12px", borderRadius: "50%", background: "#f59e0b" }}></span>
              Pending ({pendingTasks.length})
            </h2>
            <div style={{ background: "white", borderRadius: "12px", border: "1px solid #e5e7eb", overflow: "hidden" }}>
              {pendingTasks.map((task) => (
                <TaskRow
                  key={task.id}
                  task={task}
                  onToggle={handleToggle}
                  onDelete={handleDelete}
                  onEdit={() => startEdit(task)}
                  onView={() => setViewingTask(task)}
                />
              ))}
            </div>
          </div>
        )}

        {/* Completed Tasks */}
        {completedTasks.length > 0 && (
          <div>
            <h2 style={{ fontSize: "1.125rem", fontWeight: "600", color: "#374151", marginBottom: "1rem", display: "flex", alignItems: "center", gap: "0.5rem" }}>
              <span style={{ width: "12px", height: "12px", borderRadius: "50%", background: "#22c55e" }}></span>
              Completed ({completedTasks.length})
            </h2>
            <div style={{ background: "white", borderRadius: "12px", border: "1px solid #e5e7eb", overflow: "hidden", opacity: 0.75 }}>
              {completedTasks.map((task) => (
                <TaskRow
                  key={task.id}
                  task={task}
                  onToggle={handleToggle}
                  onDelete={handleDelete}
                  onEdit={() => startEdit(task)}
                  onView={() => setViewingTask(task)}
                  completed
                />
              ))}
            </div>
          </div>
        )}

        {/* Empty State */}
        {tasks.length === 0 && !showAddForm && (
          <div style={{ background: "white", borderRadius: "12px", border: "1px solid #e5e7eb", padding: "3rem", textAlign: "center" }}>
            <div style={{ width: "80px", height: "80px", borderRadius: "50%", background: "#ede9fe", display: "flex", alignItems: "center", justifyContent: "center", margin: "0 auto 1.5rem" }}>
              <span style={{ color: "#7c3aed" }}><IconTask /></span>
            </div>
            <h3 style={{ fontSize: "1.25rem", fontWeight: "600", color: "#111827", marginBottom: "0.5rem" }}>No tasks yet</h3>
            <p style={{ color: "#6b7280", marginBottom: "1.5rem" }}>Get started by creating your first task</p>
            <button
              onClick={() => setShowAddForm(true)}
              style={{
                display: "inline-flex", alignItems: "center", gap: "0.5rem",
                padding: "0.625rem 1.25rem", background: "#7c3aed", color: "white",
                borderRadius: "8px", fontWeight: "500", border: "none", cursor: "pointer"
              }}
            >
              <IconAdd />
              Add Your First Task
            </button>
          </div>
        )}
      </main>

      <FloatingChatbot />

      <style jsx global>{`
        @media (max-width: 767px) {
          .desktop-menu { display: none !important; }
          .mobile-menu-btn { display: block !important; }
        }
        .task-row:hover .task-actions { opacity: 1 !important; }
      `}</style>
    </div>
  );
}

// Task Row Component
function TaskRow({
  task,
  onToggle,
  onDelete,
  onEdit,
  onView,
  completed = false,
}: {
  task: Task;
  onToggle: (id: number) => void;
  onDelete: (id: number) => void;
  onEdit: () => void;
  onView: () => void;
  completed?: boolean;
}) {
  return (
    <div
      className="task-row"
      style={{
        display: "flex", alignItems: "center", gap: "1rem", padding: "1rem 1.25rem",
        borderBottom: "1px solid #f3f4f6", background: completed ? "#f9fafb" : "white",
        transition: "background 0.15s"
      }}
    >
      <button
        onClick={() => onToggle(task.id)}
        title={completed ? "Mark as incomplete" : "Mark as complete"}
        style={{
          width: "20px", height: "20px", borderRadius: "50%", border: `2px solid ${completed ? "#22c55e" : "#d1d5db"}`,
          display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0,
          background: completed ? "#22c55e" : "transparent", color: "white", cursor: "pointer", padding: 0
        }}
      >
        {completed && <IconCheck />}
      </button>

      <div style={{ flex: 1, minWidth: 0, cursor: "pointer" }} onClick={onView}>
        <p style={{
          fontSize: "0.9375rem", fontWeight: "500", color: completed ? "#9ca3af" : "#111827",
          textDecoration: completed ? "line-through" : "none",
          margin: 0, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis"
        }}>
          {task.title}
        </p>
        {task.description && (
          <p style={{ fontSize: "0.8125rem", color: "#9ca3af", margin: "0.125rem 0 0", whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>{task.description}</p>
        )}
      </div>

      <div className="task-actions" style={{ display: "flex", gap: "0.25rem", opacity: 0, transition: "opacity 0.2s" }}>
        <button
          onClick={onView}
          title="View Details"
          style={{ padding: "0.5rem", color: "#9ca3af", background: "transparent", border: "none", cursor: "pointer", borderRadius: "6px" }}
          onMouseOver={(e) => e.currentTarget.style.color = "#2563eb"}
          onMouseOut={(e) => e.currentTarget.style.color = "#9ca3af"}
        >
          <IconView />
        </button>
        <button
          onClick={onEdit}
          title="Edit Task"
          style={{ padding: "0.5rem", color: "#9ca3af", background: "transparent", border: "none", cursor: "pointer", borderRadius: "6px" }}
          onMouseOver={(e) => e.currentTarget.style.color = "#2563eb"}
          onMouseOut={(e) => e.currentTarget.style.color = "#9ca3af"}
        >
          <IconEdit />
        </button>
        <button
          onClick={() => onDelete(task.id)}
          title="Delete Task"
          style={{ padding: "0.5rem", color: "#9ca3af", background: "transparent", border: "none", cursor: "pointer", borderRadius: "6px" }}
          onMouseOver={(e) => e.currentTarget.style.color = "#dc2626"}
          onMouseOut={(e) => e.currentTarget.style.color = "#9ca3af"}
        >
          <IconDelete />
        </button>
      </div>
    </div>
  );
}
