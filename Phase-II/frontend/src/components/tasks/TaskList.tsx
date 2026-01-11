"use client";

export function TaskItem({ task, onToggle, onDelete }: { task: any, onToggle: (id: number) => void, onDelete: (id: number) => void }) {
  return (
    <div className="flex items-center justify-between p-4 border-b">
      <div className="flex items-center space-x-3">
        <input
          type="checkbox"
          checked={task.completed}
          onChange={() => onToggle(task.id)}
          className="h-5 w-5"
        />
        <span className={task.completed ? "line-through text-gray-500" : ""}>
          {task.title}
        </span>
      </div>
      <button
        onClick={() => onDelete(task.id)}
        className="text-red-600 hover:text-red-800"
      >
        Delete
      </button>
    </div>
  );
}

export function TaskList({ tasks, onToggle, onDelete }: { tasks: any[], onToggle: (id: number) => void, onDelete: (id: number) => void }) {
  return (
    <div className="space-y-2">
      {tasks.length === 0 ? (
        <p className="text-gray-500 text-center py-4">No tasks found. Add one below!</p>
      ) : (
        tasks.map((task) => (
          <TaskItem
            key={task.id}
            task={task}
            onToggle={onToggle}
            onDelete={onDelete}
          />
        ))
      )}
    </div>
  );
}
