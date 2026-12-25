// Bhootu shared types (TypeScript) — web, Android overlay and Windows app agree on these shapes.
export type Mood = "happy" | "love" | "sleepy" | "dancing" | "surprised";
export interface BhootuTask { id: number; title: string; done: boolean; }
export interface BhootuSettings { name: string; speed: number; size: number; chatter: boolean; wander: boolean; sound: boolean; }
export interface MoodState { mood: Mood; score: number; }
