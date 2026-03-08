from fastapi import FastAPI, HTTPException, Request, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from pydantic import BaseModel
import json
import os
from pathlib import Path

from models import ChatRequest, ChatResponse
from data import get_learner_by_id, get_all_learners, sample_learners, save_data, CATEGORY_LABELS
from chatbot import call_gemini, generate_local_response, build_system_prompt

app = FastAPI(
    title="Next Step Coach",
    description="AI-powered learning companion",
    version="1.0.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files and templates
BASE_DIR = Path(__file__).resolve().parent
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

# Environment variable to control AI usage
USE_AI = os.getenv("USE_AI", "false").lower() == "true"


def get_learner_stats(learner):
    """Calculate stats for a learner."""
    concepts = learner.concepts
    recommendations = learner.recommendations
    
    mastered_count = len([c for c in concepts if c.status == "mastered"])
    learning_count = len([c for c in concepts if c.status == "learning"])
    weak_count = len([c for c in concepts if c.status == "weak"])
    not_started = len([c for c in concepts if c.status == "not-started"])
    total_concepts = len(concepts)
    
    overall_mastery = round(sum(c.mastery for c in concepts) / total_concepts) if total_concepts else 0
    readiness = min(100, round(overall_mastery * 1.2))
    
    return {
        "overall_mastery": overall_mastery,
        "mastered_count": mastered_count,
        "learning_count": learning_count,
        "weak_count": weak_count,
        "not_started": not_started,
        "total_concepts": total_concepts,
        "completed_recs": len([r for r in recommendations if r.completed]),
        "readiness": readiness,
    }


def get_recommendation_actions(learner):
    """Build action links (resources, scenarios) for each recommendation."""
    rec_actions = {}
    
    for rec in learner.recommendations:
        concept_lower = rec.concept.lower()
        concept_words = [w for w in concept_lower.replace('—', ' ').replace('-', ' ').split() if len(w) > 2]
        
        matched_resources = []
        for res in learner.resources:
            res_text = (res.title + ' ' + res.reason).lower()
            if any(word in res_text for word in concept_words):
                matched_resources.append(res)
        
        matched_scenarios = []
        for scenario in learner.scenarios:
            scenario_text = (scenario.title + ' ' + scenario.description + ' ' + ' '.join(scenario.skills_tested)).lower()
            if any(word in scenario_text for word in concept_words):
                matched_scenarios.append(scenario)
        
        rec_actions[rec.id] = {
            "resources": matched_resources[:2],
            "scenarios": matched_scenarios[:1],
            "primary_resource": matched_resources[0] if matched_resources else None,
            "primary_scenario": matched_scenarios[0] if matched_scenarios else None,
        }
    
    return rec_actions


def get_selected_learner(request: Request):
    """Get the currently selected learner from query params or default."""
    learner_id = request.query_params.get("learner")
    if learner_id:
        learner = get_learner_by_id(learner_id)
        if learner:
            return learner
    return sample_learners[0] if sample_learners else None


# ─── HTML Pages ─────────────────────────────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    """Dashboard page."""
    learner = get_selected_learner(request)
    stats = get_learner_stats(learner)
    rec_actions = get_recommendation_actions(learner)
    
    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "learner": learner,
        "all_learners": sample_learners,
        "stats": stats,
        "category_labels": CATEGORY_LABELS,
        "rec_actions": rec_actions,
        "active_page": "dashboard",
    })


@app.get("/map", response_class=HTMLResponse)
async def learning_map(request: Request):
    """Learning map page."""
    learner = get_selected_learner(request)
    
    concepts_data = [c.model_dump() for c in learner.concepts]
    
    return templates.TemplateResponse("learning_map.html", {
        "request": request,
        "learner": learner,
        "all_learners": sample_learners,
        "concepts_json": json.dumps(concepts_data),
        "active_page": "map",
    })


@app.get("/resources", response_class=HTMLResponse)
async def resources(request: Request):
    """Resources page."""
    learner = get_selected_learner(request)
    
    return templates.TemplateResponse("resources.html", {
        "request": request,
        "learner": learner,
        "all_learners": sample_learners,
        "active_page": "resources",
    })


@app.get("/practice", response_class=HTMLResponse)
async def practice(request: Request):
    """Practice scenarios page."""
    learner = get_selected_learner(request)
    
    return templates.TemplateResponse("practice.html", {
        "request": request,
        "learner": learner,
        "all_learners": sample_learners,
        "active_page": "practice",
    })


@app.get("/analytics", response_class=HTMLResponse)
async def analytics(request: Request):
    """Analytics page."""
    learner = get_selected_learner(request)
    stats = get_learner_stats(learner)
    
    sorted_skills = sorted(learner.profile.subtopic_confidence, key=lambda x: x.confidence, reverse=True)
    strongest = sorted_skills[:3]
    weakest = sorted_skills[-3:][::-1]
    
    return templates.TemplateResponse("analytics.html", {
        "request": request,
        "learner": learner,
        "all_learners": sample_learners,
        "stats": stats,
        "strongest": strongest,
        "weakest": weakest,
        "active_page": "analytics",
    })


@app.get("/profile", response_class=HTMLResponse)
async def profile(request: Request):
    """Profile page."""
    learner = get_selected_learner(request)
    
    return templates.TemplateResponse("profile.html", {
        "request": request,
        "learner": learner,
        "all_learners": sample_learners,
        "active_page": "profile",
    })


# ─── API Endpoints ─────────────────────────────────────────────────────────────

@app.get("/health")
async def health():
    """Health check."""
    return {
        "status": "healthy",
        "version": "1.0.0",
        "ai_enabled": USE_AI,
    }


@app.get("/api/learners")
async def get_learners():
    """Get all learners (summary info only)."""
    return [
        {
            "id": learner.profile.id,
            "name": learner.profile.name,
            "avatar": learner.profile.avatar,
            "target_topic": learner.profile.target_topic,
            "role": learner.profile.role,
            "proficiency_level": learner.profile.proficiency_level,
        }
        for learner in sample_learners
    ]


@app.get("/api/learners/{learner_id}")
async def get_learner(learner_id: str):
    """Get full learner data by ID."""
    learner = get_learner_by_id(learner_id)
    if not learner:
        raise HTTPException(status_code=404, detail=f"Learner '{learner_id}' not found")
    return learner.model_dump()


class ToggleCompleteRequest(BaseModel):
    recommendation_id: str


@app.post("/api/learners/{learner_id}/recommendations/toggle")
async def toggle_recommendation_complete(learner_id: str, request: ToggleCompleteRequest):
    """Toggle a recommendation's completed status."""
    learner = get_learner_by_id(learner_id)
    if not learner:
        raise HTTPException(status_code=404, detail=f"Learner '{learner_id}' not found")

    for rec in learner.recommendations:
        if rec.id == request.recommendation_id:
            rec.completed = not rec.completed
            save_data()
            return {"success": True, "completed": rec.completed}

    raise HTTPException(status_code=404, detail=f"Recommendation '{request.recommendation_id}' not found")


@app.post("/api/toggle-recommendation")
async def toggle_recommendation_form(
    learner_id: str = Form(...),
    recommendation_id: str = Form(...)
):
    """Toggle a recommendation (form submission)."""
    learner = get_learner_by_id(learner_id)
    if not learner:
        raise HTTPException(status_code=404, detail=f"Learner '{learner_id}' not found")

    for rec in learner.recommendations:
        if rec.id == recommendation_id:
            rec.completed = not rec.completed
            save_data()
            break

    return RedirectResponse(url=f"/?learner={learner_id}", status_code=303)


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Chat with CoachPilot AI assistant."""
    learner = get_learner_by_id(request.learner_id)
    if not learner:
        raise HTTPException(status_code=404, detail=f"Learner '{request.learner_id}' not found")

    if not request.messages:
        raise HTTPException(status_code=400, detail="No messages provided")

    try:
        user_message = request.messages[-1].content
        
        if USE_AI:
            try:
                system_prompt = build_system_prompt(learner)
                response_text = await call_gemini(request.messages, system_prompt)
                _, suggestions = generate_local_response(user_message, learner)
            except Exception as e:
                response_text, suggestions = generate_local_response(user_message, learner)
        else:
            response_text, suggestions = generate_local_response(user_message, learner)

        return ChatResponse(response=response_text, suggestions=suggestions)

    except Exception as e:
        return ChatResponse(response="", suggestions=[], error=str(e))


@app.get("/api/learners/{learner_id}/analytics")
async def get_learner_analytics(learner_id: str):
    """Get computed analytics for a learner."""
    learner = get_learner_by_id(learner_id)
    if not learner:
        raise HTTPException(status_code=404, detail=f"Learner '{learner_id}' not found")

    stats = get_learner_stats(learner)
    return {
        **stats,
        "weekly_hours_target": learner.profile.weekly_hours,
        "deadline": learner.profile.deadline,
        "progress_history": [p.model_dump() for p in learner.progress],
    }


class PracticeSubmission(BaseModel):
    scenario_id: str
    code: str


class PracticeFeedback(BaseModel):
    score: int
    feedback: str
    strengths: list[str]
    improvements: list[str]
    passed: bool


@app.post("/api/learners/{learner_id}/practice/evaluate", response_model=PracticeFeedback)
async def evaluate_practice(learner_id: str, submission: PracticeSubmission):
    """Evaluate a practice submission and provide feedback."""
    learner = get_learner_by_id(learner_id)
    if not learner:
        raise HTTPException(status_code=404, detail=f"Learner '{learner_id}' not found")
    
    scenario = None
    for s in learner.scenarios:
        if s.id == submission.scenario_id:
            scenario = s
            break
    
    if not scenario:
        raise HTTPException(status_code=404, detail=f"Scenario '{submission.scenario_id}' not found")
    
    code = submission.code.lower()
    strengths = []
    improvements = []
    
    for concept in scenario.expected_concepts:
        concept_lower = concept.lower()
        keywords = concept_lower.replace(' ', '|').split('|')
        if any(kw in code for kw in keywords if len(kw) > 2):
            strengths.append(f"Good use of {concept}")
        else:
            improvements.append(f"Consider using {concept}")
    
    for rubric_item in scenario.rubric:
        rubric_words = [w for w in rubric_item.lower().split() if len(w) > 3]
        if any(w in code for w in rubric_words):
            if rubric_item not in [s.replace("Good use of ", "") for s in strengths]:
                strengths.append(f"Addresses: {rubric_item}")
    
    total_criteria = len(scenario.expected_concepts) + len(scenario.rubric)
    matched_criteria = len(strengths)
    score = min(100, int((matched_criteria / max(total_criteria, 1)) * 100) + 10)
    
    passed = score >= 60
    
    if passed:
        feedback = f"Great job on '{scenario.title}'! Your solution demonstrates understanding of the key concepts."
    else:
        feedback = f"Good effort on '{scenario.title}'! Review the hints and sample solution to improve your approach."
    
    return PracticeFeedback(
        score=score,
        feedback=feedback,
        strengths=strengths[:5],
        improvements=improvements[:5],
        passed=passed
    )


# ─── Run Server ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
