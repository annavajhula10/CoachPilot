from pydantic import BaseModel
from typing import Optional
from datetime import date


class SubtopicConfidence(BaseModel):
    name: str
    confidence: int
    last_practiced: Optional[str] = None


class LearnerProfile(BaseModel):
    id: str
    name: str
    avatar: str
    target_topic: str
    proficiency_level: str
    role: str
    years_experience: int
    background: str
    subtopic_confidence: list[SubtopicConfidence]
    goals: list[str]
    desired_outcome: str
    weekly_hours: int
    deadline: Optional[str] = None
    urgency: str
    preferred_formats: list[str]
    preferred_difficulty: str


class LearningHistory(BaseModel):
    topic: str
    completed: bool = False
    score: Optional[int] = None
    time_spent_minutes: int
    revisit_count: int
    skipped: bool
    engagement_level: str
    date: str


class Recommendation(BaseModel):
    id: str
    concept: str
    category: str
    priority: str
    estimated_minutes: int
    reason: str
    unlocks_next: list[str]
    confidence: int
    completed: bool = False


class Concept(BaseModel):
    id: str
    name: str
    mastery: int
    status: str
    dependencies: list[str]
    description: str
    why_it_matters: str
    recommended_action: str
    x: int
    y: int


class Scenario(BaseModel):
    id: str
    title: str
    difficulty: str
    estimated_minutes: int
    skills_tested: list[str]
    description: str
    rubric: list[str]
    starter_code: str = ""
    hints: list[str] = []
    sample_solution: str = ""
    expected_concepts: list[str] = []


class ResourceSnippet(BaseModel):
    timestamp_start: str
    timestamp_end: str
    description: str


class Resource(BaseModel):
    id: str
    title: str
    type: str
    url: str
    creator: str
    reason: str
    snippet: Optional[ResourceSnippet] = None


class Progress(BaseModel):
    date: str
    mastery: int
    concepts_learned: int


class LearnerData(BaseModel):
    profile: LearnerProfile
    history: list[LearningHistory]
    recommendations: list[Recommendation]
    concepts: list[Concept]
    scenarios: list[Scenario]
    resources: list[Resource]
    progress: list[Progress]


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[ChatMessage]
    learner_id: str


class ChatResponse(BaseModel):
    response: str
    suggestions: list[str] = []
    error: Optional[str] = None
