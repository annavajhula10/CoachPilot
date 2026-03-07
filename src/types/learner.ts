export type ProficiencyLevel = 'beginner' | 'intermediate' | 'advanced' | 'expert';
export type ContentFormat = 'videos' | 'articles' | 'exercises' | 'projects' | 'flashcards' | 'coaching';
export type RecommendationCategory =
  | 'fill-prerequisite'
  | 'strengthen-weak'
  | 'practice-application'
  | 'advance-next-level'
  | 'review-before-forgetting'
  | 'job-relevance';

export interface SubtopicConfidence {
  name: string;
  confidence: number; // 0-100
  lastPracticed?: string;
}

export interface LearnerProfile {
  id: string;
  name: string;
  avatar: string;
  targetTopic: string;
  proficiencyLevel: ProficiencyLevel;
  role: string;
  yearsExperience: number;
  background: string;
  subtopicConfidence: SubtopicConfidence[];
  goals: string[];
  desiredOutcome: string;
  weeklyHours: number;
  deadline?: string;
  urgency: 'low' | 'medium' | 'high';
  preferredFormats: ContentFormat[];
  preferredDifficulty: ProficiencyLevel;
}

export interface LearningHistoryEntry {
  topic: string;
  completed: boolean;
  score?: number;
  timeSpentMinutes: number;
  revisitCount: number;
  skipped: boolean;
  engagementLevel: 'low' | 'medium' | 'high';
  date: string;
}

export interface Recommendation {
  id: string;
  concept: string;
  category: RecommendationCategory;
  priority: 'critical' | 'high' | 'medium' | 'low';
  estimatedMinutes: number;
  reason: string;
  unlocksNext: string[];
  confidence: number;
  completed: boolean;
}

export interface ConceptNode {
  id: string;
  name: string;
  mastery: number;
  status: 'mastered' | 'learning' | 'weak' | 'not-started' | 'recommended';
  dependencies: string[];
  description: string;
  whyItMatters: string;
  recommendedAction: string;
  x?: number;
  y?: number;
}

export interface PracticeScenario {
  id: string;
  title: string;
  difficulty: ProficiencyLevel;
  estimatedMinutes: number;
  skillsTested: string[];
  description: string;
  rubric: string[];
}

export interface ExternalResource {
  id: string;
  title: string;
  type: 'article' | 'documentation' | 'tutorial' | 'book' | 'course' | 'video';
  url: string;
  creator: string;
  reason: string;
  snippet?: {
    timestampStart: string;
    timestampEnd: string;
    description: string;
  };
}

export interface ProgressData {
  date: string;
  mastery: number;
  conceptsLearned: number;
}

export interface LearnerData {
  profile: LearnerProfile;
  history: LearningHistoryEntry[];
  recommendations: Recommendation[];
  concepts: ConceptNode[];
  scenarios: PracticeScenario[];
  resources: ExternalResource[];
  progress: ProgressData[];
}
