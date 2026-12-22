import api from "./client";

export type EducationLevel = { id: number; name: string; order: number };
export type Subject = {
  id: number; name: string; description: string; icon: string;
  cover_url: string; levels: EducationLevel[];
};
export type Topic = {
  id: number; subject: number; parent: number | null; title: string; order: number;
};
export type RevisionQuestion = { id: number; question: string; answer: string; order: number };
export type StudyAttachment = {
  id: number; title: string; file: string; file_url: string; uploaded_at: string;
};
export type StudyNote = {
  id: number; topic: number; title: string;
  introduction: string; objectives: string; content: string; summary: string;
  is_published: boolean; questions: RevisionQuestion[];
  attachments: StudyAttachment[];
  created_at: string; updated_at: string;
};

export const fetchSubjects = () =>
  api.get<Subject[]>("/subjects/").then((r) => r.data);

export const fetchTopics = (params: { subject?: number; parent?: number | "null"; q?: string }) =>
  api.get<Topic[]>("/topics/", { params }).then((r) => r.data);

export const fetchStudyNotes = (params?: Record<string, any>) =>
  api.get<StudyNote[]>("/study-notes/", { params }).then((r) => r.data);

export const fetchStudyNote = (id: number) =>
  api.get<StudyNote>(`/study-notes/${id}/`).then((r) => r.data);

export const fetchBookmarks = () =>
  api.get("/bookmarks/").then((r) => r.data);

export const addBookmark = (study_note: number) =>
  api.post("/bookmarks/", { study_note }).then((r) => r.data);

export const removeBookmark = (id: number) =>
  api.delete(`/bookmarks/${id}/`).then((r) => r.data);

export const markProgress = (topic: number, completed = true) =>
  api.post("/progress/", { topic, completed }).then((r) => r.data);

export const fetchProgress = () =>
  api.get("/progress/").then((r) => r.data);

export const globalSearch = (q: string) =>
  api.get("/search/", { params: { q } }).then((r) => r.data);