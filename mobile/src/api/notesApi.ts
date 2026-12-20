import api from "./client";

export type Note = {
  id: number;
  title: string;
  content: string;
  category: number | null;
  category_name?: string | null;
  color: string;
  is_pinned: boolean;
  is_favourite: boolean;
  is_archived: boolean;
  is_trashed: boolean;
  created_at: string;
  updated_at: string;
};

export const fetchNotes = (params?: Record<string, any>) =>
  api.get<Note[]>("/notes/", { params }).then((r) => r.data);

export const fetchStats = () =>
  api.get("/notes/stats/").then((r) => r.data);

export const fetchNote = (id: number) =>
  api.get<Note>(`/notes/${id}/`).then((r) => r.data);

export const createNote = (data: Partial<Note>) =>
  api.post<Note>("/notes/", data).then((r) => r.data);

export const updateNote = (id: number, data: Partial<Note>) =>
  api.put<Note>(`/notes/${id}/`, data).then((r) => r.data);

export const deleteNote = (id: number) =>
  api.delete(`/notes/${id}/`).then((r) => r.data);

export const togglePin = (id: number) =>
  api.post(`/notes/${id}/toggle_pin/`).then((r) => r.data);

export const toggleFavourite = (id: number) =>
  api.post(`/notes/${id}/toggle_favourite/`).then((r) => r.data);

export const toggleArchive = (id: number) =>
  api.post(`/notes/${id}/toggle_archive/`).then((r) => r.data);

export const toggleTrash = (id: number) =>
  api.post(`/notes/${id}/toggle_trash/`).then((r) => r.data);

export const fetchCategories = () =>
  api.get("/categories/").then((r) => r.data);

export const createCategory = (name: string, color = "#2563eb") =>
  api.post("/categories/", { name, color }).then((r) => r.data);

export const deleteCategory = (id: number) =>
  api.delete(`/categories/${id}/`).then((r) => r.data);