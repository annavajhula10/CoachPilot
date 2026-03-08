import os
import httpx
from models import LearnerData, ChatMessage

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyDxOroZrds6sSRGgynpOoLM_g6hencRusc")
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"


def build_system_prompt(learner: LearnerData) -> str:
    """Build a system prompt with learner context for personalized responses."""
    profile = learner.profile
    weak_concepts = [c for c in learner.concepts if c.status == "weak"]
    mastered_concepts = [c for c in learner.concepts if c.status == "mastered"]
    top_recs = [r for r in learner.recommendations if not r.completed][:5]

    subtopic_str = "\n".join(
        f"- {s.name}: {s.confidence}%" for s in profile.subtopic_confidence
    )
    weak_str = "\n".join(
        f"- {c.name} ({c.mastery}% mastery): {c.recommended_action}" for c in weak_concepts
    ) or "None identified"
    mastered_str = ", ".join(c.name for c in mastered_concepts) or "None yet"
    recs_str = "\n".join(
        f"{i+1}. {r.concept} ({r.priority} priority, {r.estimated_minutes} min) - {r.reason}"
        for i, r in enumerate(top_recs)
    )
    resources_str = "\n".join(
        f"- {r.title} ({r.type}) by {r.creator}: {r.reason}"
        for r in learner.resources[:4]
    )

    return f"""You are CoachPilot, an AI learning coach for Next Step Coach. You're warm, encouraging, and precise.

CURRENT LEARNER PROFILE:
- Name: {profile.name}
- Role: {profile.role}
- Learning: {profile.target_topic}
- Level: {profile.proficiency_level}
- Weekly study hours: {profile.weekly_hours}
- Deadline: {profile.deadline or 'None set'}
- Goals: {', '.join(profile.goals)}
- Desired outcome: {profile.desired_outcome}
- Preferred formats: {', '.join(profile.preferred_formats)}

SKILL CONFIDENCE:
{subtopic_str}

WEAK AREAS (need work):
{weak_str}

MASTERED CONCEPTS:
{mastered_str}

TOP RECOMMENDATIONS:
{recs_str}

AVAILABLE RESOURCES:
{resources_str}

INSTRUCTIONS:
- Be concise but helpful (2-4 paragraphs max)
- Use the learner's data to personalize responses
- When asked what to learn, reference their recommendations and weak areas
- When recommending resources, use the ones from their profile
- For study plans, consider their weekly hours and deadline
- Use markdown formatting (**bold**, *italic*, bullet points)
- Be encouraging and supportive"""


async def call_gemini(messages: list[ChatMessage], system_prompt: str) -> str:
    """Call the Gemini API with the given messages and system prompt."""
    history = [
        {"role": "user" if m.role == "user" else "model", "parts": [{"text": m.content}]}
        for m in messages[:-1]
    ]
    last_message = messages[-1]

    body = {
        "contents": [
            *history,
            {"role": "user", "parts": [{"text": last_message.content}]},
        ],
        "generationConfig": {
            "temperature": 0.8,
            "topK": 40,
            "topP": 0.95,
            "maxOutputTokens": 1024,
        },
        "systemInstruction": {"parts": [{"text": system_prompt}]},
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{GEMINI_API_URL}?key={GEMINI_API_KEY}",
            json=body,
            headers={"Content-Type": "application/json"},
            timeout=30.0,
        )

        if response.status_code != 200:
            error_data = response.json()
            error_msg = error_data.get("error", {}).get("message", f"API error: {response.status_code}")
            raise Exception(error_msg)

        data = response.json()
        return data.get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "No response received.")


def generate_suggestions(query: str, response_type: str, learner: LearnerData) -> list[str]:
    """Generate contextual follow-up question suggestions based on the response type."""
    profile = learner.profile
    recommendations = learner.recommendations
    concepts = learner.concepts
    
    weak_concepts = [c for c in concepts if c.status == "weak"]
    top_recs = [r for r in recommendations if not r.completed][:3]
    
    suggestions_map = {
        "greeting": [
            "What should I learn next?",
            "Show my progress",
            "Create a study plan",
        ],
        "thanks": [
            "What's my next step?",
            "Show my weak areas",
            "Recommend resources",
        ],
        "confirmation": [
            "Show me more resources",
            "Create a study plan",
            "What are my weak areas?",
        ],
        "negative": [
            "What should I learn next?",
            "Show my progress",
            "Recommend resources",
        ],
        "concept": [
            f"Show resources for this topic",
            "What should I learn next?",
            "Create a study plan for this",
        ],
        "recommendations": [
            f"Tell me about {top_recs[0].concept}" if top_recs else "Show my progress",
            "Show me resources",
            "Create a study plan",
        ],
        "weak_areas": [
            f"Help me with {weak_concepts[0].name}" if weak_concepts else "What should I learn next?",
            "Create a focused study plan",
            "Show resources for weak areas",
        ],
        "resources": [
            "Show me video resources",
            "Create a study plan",
            "What should I focus on first?",
        ],
        "study_plan": [
            f"Tell me about {top_recs[0].concept}" if top_recs else "Show my progress",
            "Show me resources",
            "What are my weak areas?",
        ],
        "progress": [
            "What should I learn next?",
            "Show my weak areas",
            "Create a study plan",
        ],
        "goals": [
            "Create a study plan",
            "What should I learn next?",
            "Show my progress",
        ],
        "time": [
            "Create a study plan",
            "What should I focus on?",
            "Show my progress",
        ],
        "motivation": [
            "What should I learn next?",
            "Show my progress",
            "Create a fun study plan",
        ],
        "capabilities": [
            "What should I learn next?",
            "Show my weak areas",
            "Create a study plan",
        ],
        "fallback": [
            "What should I learn next?",
            "Show my progress",
            "Recommend resources",
        ],
    }
    
    return suggestions_map.get(response_type, suggestions_map["fallback"])


def detect_intent(query: str, learner: LearnerData) -> dict:
    """Detect the user's intent from their query."""
    lower_query = query.lower().strip()
    words = lower_query.split()
    
    intent = {
        "type": "unknown",
        "concept": None,
        "resource_type": None,
        "is_question": False,
        "question_word": None,
        "topic_keyword": None,
    }
    
    # Detect if it's a question
    question_words = ["what", "how", "why", "when", "where", "which", "who", "can", "could", "should", "would", "is", "are", "do", "does", "will"]
    if lower_query.endswith("?") or (words and words[0] in question_words):
        intent["is_question"] = True
        if words and words[0] in question_words:
            intent["question_word"] = words[0]
    
    # Check for specific concepts mentioned
    for concept in learner.concepts:
        if concept.name.lower() in lower_query:
            intent["concept"] = concept
            break
    
    # Check for resource type mentioned
    for res_type in ["video", "course", "article", "book", "tutorial", "videos", "courses", "articles", "books", "tutorials"]:
        if res_type in lower_query:
            intent["resource_type"] = res_type.rstrip('s')
            break
    
    # Detect intent type based on patterns (ORDER MATTERS - more specific first)
    # Casual conversation - check these FIRST
    if any(kw in lower_query for kw in ["how are you", "how're you", "how you doing", "how's it going", "what's up", "whats up", "sup", "how do you feel"]):
        intent["type"] = "casual_howami"
    elif any(kw in lower_query for kw in ["your name", "what's your name", "whats your name", "who are you", "what are you?"]):
        intent["type"] = "casual_name"
    elif "tell me about yourself" in lower_query:
        intent["type"] = "casual_identity"
    elif any(kw in lower_query for kw in ["are you real", "are you human", "are you a bot", "are you ai", "are you a robot", "are you alive"]):
        intent["type"] = "casual_identity"
    elif any(kw in lower_query for kw in ["how old are you", "your age", "when were you born", "when were you created"]):
        intent["type"] = "casual_age"
    elif any(kw in lower_query for kw in ["do you like", "what do you like", "favorite", "favourite", "do you enjoy", "what's your favorite"]):
        intent["type"] = "casual_preferences"
    elif any(kw in lower_query for kw in ["tell me a joke", "make me laugh", "say something funny", "know any jokes"]):
        intent["type"] = "casual_joke"
    elif any(kw in lower_query for kw in ["i'm bored", "im bored", "i am bored", "this is boring", "entertain me"]):
        intent["type"] = "casual_bored"
    elif any(kw in lower_query for kw in ["goodbye", "bye", "see you", "gotta go", "talk later", "catch you later", "i'm leaving", "im leaving"]):
        intent["type"] = "casual_goodbye"
    # Greetings
    elif any(kw in lower_query for kw in ["hello", "hi ", "hey ", "good morning", "good afternoon", "good evening", "howdy"]) or lower_query.strip() in ["hi", "hey"]:
        intent["type"] = "greeting"
    elif any(kw in lower_query for kw in ["thank", "thanks", "appreciate", "grateful"]):
        intent["type"] = "thanks"
    elif lower_query.strip() in ["yes", "yeah", "yep", "sure", "ok", "okay", "please", "yes please", "go ahead", "let's do it", "sounds good"]:
        intent["type"] = "confirmation"
    elif lower_query.strip() in ["no", "nope", "not really", "no thanks", "nevermind", "never mind", "nah"]:
        intent["type"] = "negative"
    # Check for specific concept FIRST before general categories
    elif intent["concept"]:
        intent["type"] = "concept_question"
    # ===== OUT-OF-SCOPE CHECKS (prioritize before generic learning queries) =====
    # Out-of-scope: Weather
    elif any(kw in lower_query for kw in ["weather", "temperature outside", "forecast", "is it raining", "is it sunny", "is it snowing"]):
        intent["type"] = "out_of_scope"
    # Out-of-scope: News/Current events
    elif any(kw in lower_query for kw in ["news today", "president", "election", "politics", "stock market", "crypto price", "bitcoin price"]):
        intent["type"] = "out_of_scope"
    # Out-of-scope: Entertainment (specific patterns to avoid false matches)
    elif any(kw in lower_query for kw in ["watch a movie", "recommend a movie", "tv show", "on netflix", "listen to music", "favorite song", "celebrity", "sports score", "game score"]):
        intent["type"] = "out_of_scope"
    # Out-of-scope: Personal tasks unrelated to learning
    elif any(kw in lower_query for kw in ["write me a", "write me an", "write a story", "write a poem", "write an essay", "do my homework", "write my code for me", "book a flight", "order food", "send an email", "call someone", "set an alarm", "set a reminder"]):
        intent["type"] = "out_of_scope"
    # Out-of-scope: Medical/Legal (sensitive - more specific)
    elif any(kw in lower_query for kw in ["medical advice", "am i sick", "diagnose me", "symptoms of", "legal advice", "can i sue", "need a lawyer", "need a doctor"]):
        intent["type"] = "out_of_scope_sensitive"
    # Out-of-scope: Math/calculations unrelated to topic
    elif any(kw in lower_query for kw in ["calculate ", "what is 2+2", "math problem", "solve this equation", "what is 5+5", "what is 10*"]) and not any(kw in lower_query for kw in learner.profile.target_topic.lower().split()):
        intent["type"] = "out_of_scope"
    # Out-of-scope: General knowledge not about their topic
    elif any(kw in lower_query for kw in ["capital of", "population of", "who invented the", "when was the", "history of the"]) and not any(kw in lower_query for kw in learner.profile.target_topic.lower().split()):
        intent["type"] = "out_of_scope"
    # Out-of-scope: Recipes/Cooking
    elif any(kw in lower_query for kw in ["recipe for", "how to cook", "how to make food", "ingredients for", "bake a cake", "make dinner"]):
        intent["type"] = "out_of_scope"
    # Out-of-scope: Translations
    elif any(kw in lower_query for kw in ["translate this", "how do you say", "in spanish", "in french", "in german", "in chinese", "in japanese"]):
        intent["type"] = "out_of_scope"
    # Out-of-scope: Shopping/E-commerce
    elif any(kw in lower_query for kw in ["buy a", "where to buy", "best price for", "amazon", "shopping"]):
        intent["type"] = "out_of_scope"
    # Out-of-scope: Directions/Travel
    elif any(kw in lower_query for kw in ["directions to", "how to get to", "distance to", "flight to", "hotel in"]):
        intent["type"] = "out_of_scope"
    # Out-of-scope: Games/Entertainment activities
    elif any(kw in lower_query for kw in ["play a game", "play games", "tell me a riddle", "play music"]):
        intent["type"] = "out_of_scope"
    # Out-of-scope: File/System access
    elif any(kw in lower_query for kw in ["access my files", "open a file", "delete a file", "access my computer", "access my phone", "search the internet", "browse the web", "google something"]):
        intent["type"] = "out_of_scope"
    # Out-of-scope: Physical/Real-world actions
    elif any(kw in lower_query for kw in ["how tall", "how old are you", "where do you live", "are you real", "are you human", "are you a robot"]):
        intent["type"] = "out_of_scope_meta"
    # Out-of-scope: Requests for personal opinions on unrelated topics
    elif any(kw in lower_query for kw in ["your favorite color", "your favorite food", "your favorite movie", "do you like", "what do you think about"]) and not any(kw in lower_query for kw in learner.profile.target_topic.lower().split()):
        intent["type"] = "out_of_scope_meta"
    
    # ===== LEARNING-RELATED INTENTS =====
    # Recommendations - highest priority for learning questions
    elif any(kw in lower_query for kw in ["learn next", "what should i learn", "recommend", "suggestion", "next step", "where to start", "start with", "begin with", "what to learn", "focus on", "work on"]):
        intent["type"] = "recommendations"
    # Weak areas
    elif any(kw in lower_query for kw in ["weak", "struggle", "struggling", "problem", "difficult", "trouble", "stuck", "help with", "don't understand", "confused", "challenging", "failing", "improve", "not good at"]):
        intent["type"] = "weak_areas"
    # Resources
    elif any(kw in lower_query for kw in ["resource", "material", "video", "course", "article", "book", "tutorial", "learn from", "watch", "read", "link"]):
        intent["type"] = "resources"
    # Study plan
    elif any(kw in lower_query for kw in ["plan", "schedule", "study plan", "routine", "timetable", "organize", "structure", "roadmap", "learning path", "curriculum"]):
        intent["type"] = "study_plan"
    # Progress
    elif any(kw in lower_query for kw in ["progress", "how am i doing", "my status", "where am i", "my level", "my mastery", "how far", "track"]):
        intent["type"] = "progress"
    # Goals
    elif any(kw in lower_query for kw in ["my goal", "objective", "aim", "target", "purpose", "why am i learning"]):
        intent["type"] = "goals"
    # Time estimates
    elif any(kw in lower_query for kw in ["how long", "time to learn", "duration", "hours needed", "minutes", "estimate", "when will i finish", "complete"]):
        intent["type"] = "time"
    # Motivation
    elif any(kw in lower_query for kw in ["motivat", "encourage", "tired", "bored", "give up", "frustrated", "overwhelm", "stress"]):
        intent["type"] = "motivation"
    # Capabilities - what can the bot do
    elif any(kw in lower_query for kw in ["what can you do", "help me with", "what do you do", "your capabilities", "your features", "how to use you"]):
        intent["type"] = "capabilities"
    # How-to questions (more specific patterns)
    elif any(kw in lower_query for kw in ["how do i", "how to", "how can i", "best way to", "way to learn"]):
        intent["type"] = "how_to"
    # Comparison
    elif any(kw in lower_query for kw in ["difference between", "compare", " vs ", "versus", "which is better", "which one"]):
        intent["type"] = "comparison"
    # Examples/Practice
    elif any(kw in lower_query for kw in ["example", "show me how", "demonstrate", "practice", "exercise", "let me try"]):
        intent["type"] = "example"
    # Tips
    elif any(kw in lower_query for kw in ["tip", "advice", "hint", "trick", "shortcut", "quick tip"]):
        intent["type"] = "tips"
    # Explanation - "what is X", "explain X", etc.
    elif any(kw in lower_query for kw in ["explain", "teach me", "tell me about", "define", "meaning of", "what is a ", "what is the ", "what are "]):
        intent["type"] = "explanation"
    # Generic "what is" without article - could be asking about anything
    elif "what is " in lower_query or "what's " in lower_query:
        intent["type"] = "explanation"
    
    return intent


def generate_local_response(query: str, learner: LearnerData) -> tuple[str, list[str]]:
    """Generate a rule-based response when the AI API is unavailable.
    Returns a tuple of (response_text, suggestions_list)."""
    lower_query = query.lower()
    profile = learner.profile
    recommendations = learner.recommendations
    concepts = learner.concepts
    resources = learner.resources

    weak_concepts = [c for c in concepts if c.status == "weak"]
    mastered_concepts = [c for c in concepts if c.status == "mastered"]
    learning_concepts = [c for c in concepts if c.status == "learning"]
    top_recs = [r for r in recommendations if not r.completed][:3]
    
    # Use intent detection
    intent = detect_intent(query, learner)
    mentioned_concept = intent["concept"]
    mentioned_resource_type = intent["resource_type"]

    # Greetings
    if intent["type"] == "greeting":
        import random
        greetings = [
            f"Hey {profile.name.split()[0]}! Great to see you here. Ready to continue your **{profile.target_topic}** journey?",
            f"Hi there, {profile.name.split()[0]}! How's it going? What would you like to work on today?",
            f"Hello! Always happy to chat. What's on your mind regarding **{profile.target_topic}**?",
            f"Hey! Welcome back, {profile.name.split()[0]}. What can I help you with today?",
        ]
        response = random.choice(greetings)
        return response, generate_suggestions(query, "greeting", learner)

    # Casual: How are you?
    if intent["type"] == "casual_howami":
        import random
        responses = [
            f"I'm doing great, thanks for asking! Always energized when I get to help someone learn. How about you, {profile.name.split()[0]}? Ready to tackle some **{profile.target_topic}**?",
            f"Pretty good! I've been thinking about your learning progress actually. You're at {round(sum(c.mastery for c in concepts) / len(concepts))}% mastery - not bad at all! How are you feeling about it?",
            f"I'm well, thank you! Can't complain when I get to do what I love - helping people learn. What's on your mind today?",
            f"Doing awesome! Thanks for checking in. How are YOU doing? Ready to learn something new?",
        ]
        response = random.choice(responses)
        return response, ["What should I learn next?", "Show my progress", "I need some motivation"]

    # Casual: What's your name / Who are you?
    if intent["type"] == "casual_name":
        response = f"I'm **CoachPilot**! Think of me as your personal learning buddy. "
        response += f"I'm here to help you master **{profile.target_topic}** and reach your goals.\n\n"
        response += f"I know quite a bit about you already, {profile.name.split()[0]} - like the fact that you're a {profile.role} "
        response += f"who wants to {profile.desired_outcome.lower()}. Pretty cool, right?\n\n"
        response += "So, what can I help you with today?"
        return response, ["What can you do?", "What should I learn next?", "Tell me about my progress"]

    # Casual: Are you real / AI / robot?
    if intent["type"] == "casual_identity":
        response = f"Ha! Good question. I'm an AI assistant - CoachPilot, to be exact. "
        response += "I don't have feelings or consciousness, but I AM pretty good at helping people learn!\n\n"
        response += f"I've been trained to understand **{profile.target_topic}** and help learners like you navigate it. "
        response += "Think of me as a really knowledgeable study buddy who never gets tired and is always available.\n\n"
        response += "Now, what can this friendly AI help you with?"
        return response, ["What can you help me with?", "What should I learn next?", "Show me resources"]

    # Casual: How old are you?
    if intent["type"] == "casual_age":
        response = "Hmm, age is a funny concept for an AI! I don't really have a birthday in the traditional sense. "
        response += "But I'm constantly learning and updating, so in a way, I'm always brand new!\n\n"
        response += f"What I DO know is that I've been helping people learn **{profile.target_topic}** for a while now, "
        response += f"and I've gotten pretty good at it. Speaking of which, want to dive into some learning?"
        return response, ["What should I learn next?", "Tell me about yourself", "Show my progress"]

    # Casual: Favorites / Preferences
    if intent["type"] == "casual_preferences":
        response = f"As an AI, I don't have personal preferences the way you do, but I DO get excited about certain things!\n\n"
        response += f"For instance, I really enjoy watching learners have those 'aha!' moments. "
        response += f"And in **{profile.target_topic}**? I think **{concepts[2].name if len(concepts) > 2 else concepts[0].name}** "
        response += f"is particularly fascinating once it clicks.\n\n"
        response += f"What about you, {profile.name.split()[0]}? Any topics you're especially curious about?"
        return response, [f"Tell me about {concepts[0].name}", "What's most useful to learn?", "What should I focus on?"]

    # Casual: Tell me a joke
    if intent["type"] == "casual_joke":
        import random
        jokes = [
            f"Why do programmers prefer dark mode? Because light attracts bugs! 🐛\n\nOkay, okay, I'll stick to teaching **{profile.target_topic}**. That's where I really shine!",
            f"I'd tell you a joke about **{profile.target_topic}**, but I'm still learning the punchlines! 😄\n\nSeriously though, learning is the real adventure. What topic should we explore?",
            f"Why did the SQL query go to therapy? It had too many JOINs and couldn't find itself! 😅\n\nAlright, comedy might not be my strongest skill. But teaching? That I can do!",
            f"I asked my database for a joke. It returned NULL. 🤷\n\nLet's get back to what I'm actually good at - helping you learn!",
        ]
        response = random.choice(jokes)
        return response, ["Okay, let's learn something", "What should I study next?", "Show me resources"]

    # Casual: I'm bored
    if intent["type"] == "casual_bored":
        response = f"Bored? Well, we can't have that! Let me spice things up.\n\n"
        if learner.scenarios:
            scenario = learner.scenarios[0]
            response += f"How about a challenge? Try the **{scenario.title}** scenario - it's {scenario.difficulty} level "
            response += f"and tests skills like {', '.join(scenario.skills_tested[:3])}.\n\n"
        else:
            response += f"How about we tackle something new? You're at {round(sum(c.mastery for c in concepts) / len(concepts))}% mastery in **{profile.target_topic}**. "
            response += "There's always room to grow!\n\n"
        if weak_concepts:
            response += f"Or we could work on **{weak_concepts[0].name}** - turning a weakness into a strength is always satisfying!"
        return response, ["Show me a challenge", "What's my weakest area?", "Surprise me with something"]

    # Casual: Goodbye
    if intent["type"] == "casual_goodbye":
        import random
        goodbyes = [
            f"See you later, {profile.name.split()[0]}! Keep up the great work on **{profile.target_topic}**. You're making real progress!",
            f"Bye for now! Remember, consistency beats intensity. Even 15 minutes a day adds up. Take care!",
            f"Catch you later! Don't be a stranger - I'll be here whenever you're ready to learn more.",
            f"Goodbye, {profile.name.split()[0]}! You're at {round(sum(c.mastery for c in concepts) / len(concepts))}% mastery and climbing. See you next time!",
        ]
        response = random.choice(goodbyes)
        return response, ["Actually, one more question", "What should I review later?", "Bye!"]

    # Thanks
    if intent["type"] == "thanks":
        import random
        responses = [
            f"You're welcome! Happy to help anytime. That's what I'm here for!",
            f"No problem at all, {profile.name.split()[0]}! Is there anything else you'd like to know?",
            f"Anytime! Helping you succeed with **{profile.target_topic}** is literally my favorite thing to do.",
            f"You got it! Don't hesitate to ask if anything else comes up.",
        ]
        response = random.choice(responses)
        return response, generate_suggestions(query, "thanks", learner)

    # Out of scope questions - general
    if intent["type"] == "out_of_scope":
        import random
        responses = [
            f"Ha, I wish I could help with that! But I'm really specialized in helping you learn **{profile.target_topic}**. That's my superpower!\n\nIs there anything about your learning journey I can help with instead?",
            f"That's a bit outside my wheelhouse, {profile.name.split()[0]}! I'm your **{profile.target_topic}** coach, so I'm best at things like explaining concepts, recommending resources, or creating study plans.\n\nWhat would you like to explore?",
            f"Hmm, that's not really in my area of expertise. I'm focused on helping you master **{profile.target_topic}**.\n\nBut hey, I'm pretty good at that! Want me to suggest what to learn next or explain a tricky concept?",
            f"I'd love to help, but that's not something I can do. Think of me as your dedicated **{profile.target_topic}** tutor - I know a lot about that, but not much else!\n\nHow about we get back to your learning goals?",
        ]
        response = random.choice(responses)
        return response, ["What should I learn next?", "Explain a concept", "Show my progress"]

    # Out of scope questions - sensitive topics (medical/legal)
    if intent["type"] == "out_of_scope_sensitive":
        response = f"I appreciate you asking, but that's something I really can't help with, {profile.name.split()[0]}. "
        response += "For medical questions, please consult a healthcare professional. For legal matters, please speak with a qualified attorney.\n\n"
        response += f"What I CAN do is help you with **{profile.target_topic}**! I'm pretty good at that. "
        response += "Would you like to work on something learning-related?"
        return response, ["What should I learn next?", "Show my progress", "Create a study plan"]

    # Out of scope - meta questions about the bot itself
    if intent["type"] == "out_of_scope_meta":
        import random
        responses = [
            f"Ha! I exist purely in the digital realm - no height, no favorite foods, no physical form. I'm just really passionate about helping you learn **{profile.target_topic}**!\n\nSpeaking of which, got any learning questions for me?",
            f"Good question! I'm an AI coach, so I don't really have personal preferences or a physical existence. But I DO have a lot of knowledge about **{profile.target_topic}** that I'd love to share with you!",
            f"I'm CoachPilot - a learning assistant focused entirely on helping you master **{profile.target_topic}**. No hobbies, no favorite colors, just pure dedication to your success!\n\nWhat can I help you learn today?",
            f"That's a fun question! I'm just an AI, so I don't experience the world like you do. But I'm here 24/7 to help with **{profile.target_topic}**. What would you like to explore?",
        ]
        response = random.choice(responses)
        return response, ["What can you do?", "What should I learn next?", "Tell me about my progress"]

    # Yes/confirmation responses
    if intent["type"] == "confirmation":
        if top_recs:
            rec = top_recs[0]
            matching_resources = [r for r in resources if any(kw in r.reason.lower() for kw in rec.concept.lower().split())][:2]
            response = f"Great! Let's focus on **{rec.concept}**.\n\n"
            response += f"**Why this matters:** {rec.reason}\n\n"
            if matching_resources:
                response += "**Recommended resources:**\n"
                for res in matching_resources:
                    response += f"• {res.title} ({res.type}) by {res.creator}\n"
            else:
                response += f"Start with the basics and practice for about {rec.estimated_minutes} minutes."
            return response, generate_suggestions(query, "confirmation", learner)
        response = f"What would you like to focus on? You're currently learning **{profile.target_topic}** at the {profile.proficiency_level} level."
        return response, generate_suggestions(query, "confirmation", learner)

    # No/negative responses
    if intent["type"] == "negative":
        response = "No problem! Is there something else I can help you with? I can recommend what to learn next, show your progress, or create a study plan."
        return response, generate_suggestions(query, "negative", learner)

    # Specific concept questions (including "explain" and "tell me about")
    if mentioned_concept or intent["type"] == "concept_question":
        concept = mentioned_concept
        if concept:
            response = f"**{concept.name}**\n\n"
            response += f"📊 Your mastery: **{concept.mastery}%** ({concept.status})\n\n"
            response += f"**Description:** {concept.description}\n\n"
            response += f"**Why it matters:** {concept.why_it_matters}\n\n"
            response += f"**Recommended action:** {concept.recommended_action}"
            
            if concept.dependencies:
                dep_names = [c.name for c in concepts if c.id in concept.dependencies]
                if dep_names:
                    response += f"\n\n**Prerequisites:** {', '.join(dep_names)}"
            
            suggestions = [
                f"Show resources for {concept.name}",
                "What should I learn after this?",
                "Create a study plan",
            ]
            return response, suggestions

    # Explanation requests (general topic or concept)
    if intent["type"] == "explanation":
        # Check if asking about the main topic (e.g., "What is SQL?")
        topic_words = profile.target_topic.lower().split()
        main_topic_keywords = [w for w in topic_words if len(w) > 2 and w not in ["for", "and", "the", "with"]]
        
        if any(kw in lower_query for kw in main_topic_keywords):
            response = f"**{profile.target_topic}** - Here's what you're learning!\n\n"
            response += f"As a **{profile.role}**, you're building skills in:\n\n"
            for c in concepts[:4]:
                status_emoji = "check" if c.status == "mastered" else "book" if c.status == "learning" else "warning" if c.status == "weak" else "lock"
                response += f"- **{c.name}** ({c.mastery}% mastery) - {c.description}\n"
            response += f"\n**Your goal:** {profile.desired_outcome}\n\n"
            response += "Which specific concept would you like me to explain in detail?"
            return response, [f"Explain {concepts[0].name}", f"Explain {concepts[2].name}", "What should I learn next?"]
        
        # Try to find what they want explained - use flexible matching
        best_match = None
        best_score = 0
        
        for concept in concepts:
            # Check for exact name match
            if concept.name.lower() in lower_query:
                best_match = concept
                best_score = 100
                break
            
            # Check for partial word matches
            concept_words = [w.lower() for w in concept.name.split() if len(w) > 2]
            query_words = lower_query.split()
            matches = sum(1 for cw in concept_words if any(cw in qw or qw in cw for qw in query_words))
            if matches > best_score:
                best_score = matches
                best_match = concept
        
        if best_match and best_score > 0:
            response = f"**{best_match.name}**\n\n"
            response += f"**What it is:** {best_match.description}\n\n"
            response += f"**Why it matters:** {best_match.why_it_matters}\n\n"
            response += f"**Your current level:** {best_match.mastery}% mastery ({best_match.status})\n\n"
            response += f"**Next step:** {best_match.recommended_action}"
            return response, [f"Show resources for {best_match.name}", "What should I learn next?", "Create a study plan"]
        
        # If no concept matched, provide helpful guidance instead of generic overview
        response = f"I'd be happy to explain! Which topic would you like me to cover?\n\n"
        response += "**Your key concepts:**\n"
        for c in concepts[:5]:
            status_icon = "[done]" if c.status == "mastered" else "[learning]" if c.status == "learning" else "[weak]" if c.status == "weak" else "[locked]"
            response += f"- **{c.name}** ({c.mastery}%) {status_icon}\n"
        response += "\nTry asking 'Explain JOINs' or 'What are aggregations?'"
        return response, [f"Explain {concepts[0].name}", f"Explain {concepts[2].name}", "What should I learn next?"]

    # How-to questions
    if intent["type"] == "how_to":
        # Check if asking about a specific concept
        for concept in concepts:
            if concept.name.lower() in lower_query:
                response = f"**How to learn {concept.name}:**\n\n"
                response += f"**1. Understand the basics:** {concept.description}\n\n"
                response += f"**2. Why it matters:** {concept.why_it_matters}\n\n"
                response += f"**3. Recommended approach:** {concept.recommended_action}\n\n"
                if concept.dependencies:
                    dep_names = [c.name for c in concepts if c.id in concept.dependencies]
                    if dep_names:
                        response += f"**4. Prerequisites:** Make sure you understand {', '.join(dep_names)} first.\n\n"
                # Find related resources
                related_res = [r for r in resources if concept.name.lower() in r.reason.lower() or concept.name.lower() in r.title.lower()][:2]
                if related_res:
                    response += "**Recommended resources:**\n"
                    for res in related_res:
                        response += f"• {res.title} ({res.type})\n"
                return response, [f"Show more resources for {concept.name}", "Create a study plan", "What's next after this?"]
        
        # General how-to for the topic
        response = f"**How to learn {profile.target_topic}:**\n\n"
        response += f"Based on your profile as a {profile.role}, here's a suggested approach:\n\n"
        for i, rec in enumerate(top_recs[:3]):
            response += f"**Step {i+1}: {rec.concept}**\n"
            response += f"• {rec.reason}\n"
            response += f"• Estimated time: {rec.estimated_minutes} minutes\n\n"
        return response, ["Show me resources", "Create a detailed study plan", "What are my weak areas?"]

    # Tips and advice
    if intent["type"] == "tips":
        response = f"**Quick tips for learning {profile.target_topic}:**\n\n"
        response += f"**1. Focus on weak areas first:**\n"
        if weak_concepts:
            response += f"   Your priority should be **{weak_concepts[0].name}** ({weak_concepts[0].mastery}%)\n\n"
        else:
            response += f"   Great job! You don't have major weak areas.\n\n"
        response += f"**2. Use your preferred formats:**\n"
        response += f"   You learn best with: {', '.join(profile.preferred_formats)}\n\n"
        response += f"**3. Stay consistent:**\n"
        response += f"   With {profile.weekly_hours} hours/week, aim for regular short sessions.\n\n"
        response += f"**4. Practice actively:**\n"
        response += f"   Don't just read — try exercises and real projects!"
        return response, ["Show my study plan", "What should I learn next?", "Show resources"]

    # Examples and practice
    if intent["type"] == "example":
        # Check for scenarios/practice exercises
        scenarios = learner.scenarios
        if scenarios:
            response = f"**Practice exercises for {profile.target_topic}:**\n\n"
            for scenario in scenarios[:2]:
                response += f"**{scenario.title}** ({scenario.difficulty})\n"
                response += f"• {scenario.description[:100]}...\n"
                response += f"• Skills tested: {', '.join(scenario.skills_tested[:3])}\n"
                response += f"• Estimated time: {scenario.estimated_minutes} min\n\n"
            response += "Would you like to try one of these exercises?"
            return response, ["Tell me more about the first exercise", "Show easier exercises", "Show resources instead"]
        else:
            response = f"For practice with **{profile.target_topic}**, I recommend:\n\n"
            for res in resources[:3]:
                if "exercise" in res.reason.lower() or "practice" in res.reason.lower() or res.type == "tutorial":
                    response += f"• **{res.title}** - {res.reason}\n"
            if not response.endswith("\n\n"):
                response += "\n"
            response += "\nHands-on practice is the best way to solidify your learning!"
            return response, ["Show all resources", "Create a study plan", "What should I focus on?"]

    # Comparison questions
    if intent["type"] == "comparison":
        # Try to find concepts being compared
        compared = [c for c in concepts if c.name.lower() in lower_query]
        if len(compared) >= 2:
            c1, c2 = compared[0], compared[1]
            response = f"**Comparing {c1.name} vs {c2.name}:**\n\n"
            response += f"**{c1.name}:**\n"
            response += f"• {c1.description}\n"
            response += f"• Your mastery: {c1.mastery}%\n\n"
            response += f"**{c2.name}:**\n"
            response += f"• {c2.description}\n"
            response += f"• Your mastery: {c2.mastery}%\n\n"
            response += f"**Which to learn first:** "
            if c1.mastery < c2.mastery:
                response += f"Focus on **{c1.name}** since it needs more work."
            else:
                response += f"Focus on **{c2.name}** since it needs more work."
            return response, [f"Tell me more about {c1.name}", f"Tell me more about {c2.name}", "Create a study plan"]
        else:
            response = f"For **{profile.target_topic}**, the key concepts to compare are:\n\n"
            for c in concepts[:4]:
                response += f"• **{c.name}** - {c.mastery}% mastery - {c.description[:50]}...\n"
            response += "\nWhich specific topics would you like me to compare?"
            return response, ["What should I learn first?", "Show my weak areas", "Show my progress"]

    # Learn next / recommendations
    if intent["type"] == "recommendations":
        if not top_recs:
            response = "Great job! You've completed all your current recommendations. Keep practicing to maintain your skills!"
            return response, ["Show my progress", "Show resources", "What are my goals?"]

        response = f"Based on your progress in **{profile.target_topic}**, here's what I recommend:\n\n"
        for i, rec in enumerate(top_recs):
            response += f"**{i + 1}. {rec.concept}** ({rec.priority} priority)\n"
            response += f"• {rec.reason}\n"
            response += f"• ⏱️ {rec.estimated_minutes} minutes\n\n"
        response += "Would you like resources for any of these topics?"
        
        suggestions = [
            f"Tell me about {top_recs[0].concept}",
            "Show me resources",
            "Create a study plan",
        ]
        return response, suggestions

    # Weak areas / struggles
    if intent["type"] == "weak_areas":
        if not weak_concepts:
            response = "You don't have any weak areas right now! Keep up the great work. Focus on advancing to new concepts."
            return response, ["What should I learn next?", "Show my progress", "Show resources"]

        response = f"I've identified **{len(weak_concepts)} areas** that need attention:\n\n"
        for concept in weak_concepts:
            response += f"• **{concept.name}** - {concept.mastery}% mastery\n"
            response += f"  {concept.recommended_action}\n\n"
        response += "I recommend focusing on these before moving to advanced topics. Want me to create a focused study plan?"
        
        suggestions = [
            f"Help me with {weak_concepts[0].name}" if weak_concepts else "What should I learn next?",
            "Create a study plan",
            f"Show resources for {weak_concepts[0].name}" if weak_concepts else "Show resources",
        ]
        return response, suggestions

    # Resources
    if intent["type"] == "resources":
        type_emojis = {"video": "🎬", "course": "📚", "article": "📄", "book": "📖", "tutorial": "📝"}
        
        if mentioned_resource_type:
            filtered_resources = [r for r in resources if r.type == mentioned_resource_type]
            if filtered_resources:
                response = f"Here are **{mentioned_resource_type}** resources for **{profile.target_topic}**:\n\n"
                for res in filtered_resources[:4]:
                    emoji = type_emojis.get(res.type, "📖")
                    response += f"{emoji} **{res.title}**\n"
                    response += f"   By {res.creator}\n"
                    response += f"   {res.reason}\n\n"
                other_types = [t for t in ["video", "course", "article", "book"] if t != mentioned_resource_type]
                suggestions = [
                    f"Show me {other_types[0]} resources" if other_types else "What should I learn next?",
                    "Create a study plan",
                    "What are my weak areas?",
                ]
                return response, suggestions
        
        response = f"Here are curated resources for your **{profile.target_topic}** journey:\n\n"
        for res in resources[:4]:
            emoji = type_emojis.get(res.type, "📖")
            response += f"{emoji} **{res.title}** ({res.type})\n"
            response += f"   By {res.creator}\n"
            response += f"   {res.reason}\n\n"
        response += f"These match your preferred formats: {', '.join(profile.preferred_formats)}"
        
        suggestions = [
            "Show me video resources",
            "Create a study plan",
            "What should I focus on first?",
        ]
        return response, suggestions

    # Study plan / schedule
    if intent["type"] == "study_plan":
        weekly_hours = profile.weekly_hours
        hours_per_session = min(2, weekly_hours / 3)

        response = f"Here's a personalized study plan for **{profile.target_topic}**:\n\n"
        response += f"📅 **Weekly Goal:** {weekly_hours} hours\n\n"
        response += "**This Week's Focus:**\n"

        days = ["Day 1-2", "Day 3-4", "Day 5-6"]
        for i, rec in enumerate(top_recs):
            response += f"• {days[i]}: {rec.concept} ({rec.estimated_minutes} min)\n"

        response += f"\n**Strategy:**\n"
        response += f"• {hours_per_session:.1f}-hour sessions, {max(1, int(weekly_hours / hours_per_session))} times per week\n"

        if profile.deadline:
            response += f"• ⚠️ Deadline: {profile.deadline}\n"

        response += "\nWant me to break down any specific topic?"
        
        suggestions = [
            f"Tell me about {top_recs[0].concept}" if top_recs else "Show my progress",
            "Show me resources",
            "What are my weak areas?",
        ]
        return response, suggestions

    # Progress / how am I doing
    if intent["type"] == "progress":
        overall_mastery = round(sum(c.mastery for c in concepts) / len(concepts))
        learning_count = len(learning_concepts)
        not_started_count = len([c for c in concepts if c.status == "not-started"])

        response = "Here's your progress summary:\n\n"
        response += f"📊 **Overall Mastery:** {overall_mastery}%\n"
        response += f"✅ **Mastered:** {len(mastered_concepts)} concepts\n"
        response += f"📖 **Learning:** {learning_count} concepts\n"
        response += f"⚠️ **Weak Areas:** {len(weak_concepts)} concepts\n"
        response += f"🔒 **Not Started:** {not_started_count} concepts\n\n"

        if profile.deadline:
            response += f"You're working towards: *{profile.desired_outcome}*\n"
            response += f"Deadline: {profile.deadline}"

        suggestions = [
            "What should I learn next?",
            "Show my weak areas",
            "Create a study plan",
        ]
        return response, suggestions

    # Goals / objectives
    if intent["type"] == "goals":
        response = f"Your learning goals for **{profile.target_topic}**:\n\n"
        for i, goal in enumerate(profile.goals):
            response += f"{i + 1}. {goal}\n"
        response += f"\n**Ultimate Objective:** {profile.desired_outcome}\n"
        if profile.deadline:
            response += f"\n⏰ **Deadline:** {profile.deadline}"
        
        suggestions = [
            "Create a study plan",
            "What should I learn next?",
            "How long will it take?",
        ]
        return response, suggestions

    # Time / duration questions
    if intent["type"] == "time":
        total_time = sum(r.estimated_minutes for r in recommendations if not r.completed)
        response = f"Based on your current recommendations:\n\n"
        response += f"⏱️ **Total estimated time:** {total_time} minutes (~{total_time // 60} hours)\n"
        response += f"📅 **Your weekly commitment:** {profile.weekly_hours} hours\n"
        response += f"📈 **Estimated completion:** {max(1, total_time // (profile.weekly_hours * 60))} weeks\n"
        if profile.deadline:
            response += f"\n⚠️ **Deadline:** {profile.deadline}"
        
        suggestions = [
            "Create a study plan",
            "What should I focus on first?",
            "Show my progress",
        ]
        return response, suggestions

    # Motivation / encouragement
    if intent["type"] == "motivation":
        overall_mastery = round(sum(c.mastery for c in concepts) / len(concepts))
        response = f"I hear you, {profile.name.split()[0]}! Learning **{profile.target_topic}** is challenging, but you're making real progress.\n\n"
        response += f"🌟 You're already at **{overall_mastery}%** mastery!\n"
        response += f"✅ You've mastered **{len(mastered_concepts)}** concepts\n\n"
        response += "Remember: every expert was once a beginner. Take breaks when needed, and celebrate small wins!"
        
        suggestions = [
            "What's my easiest next step?",
            "Show my progress",
            "Create a fun study plan",
        ]
        return response, suggestions

    # What can you do / capabilities
    if intent["type"] == "capabilities":
        response = f"""I'm here to help you master **{profile.target_topic}**! Here's what I can do:

• **Recommendations** - Tell you exactly what to learn next
• **Weak Area Analysis** - Identify where you need more practice
• **Resources** - Suggest videos, courses, and articles
• **Study Plans** - Create a structured learning schedule
• **Progress Tracking** - Show how far you've come
• **Concept Explanations** - Explain any topic in your learning path

Just ask me anything about your learning journey!"""
        
        suggestions = [
            "What should I learn next?",
            "Show my weak areas",
            "Create a study plan",
        ]
        return response, suggestions

    # Try to intelligently parse the question if intent is still unknown
    if intent["is_question"]:
        # Handle "what is/are" questions about concepts
        if intent["question_word"] in ["what", "which"]:
            # Check if asking about something specific in the learner data
            for concept in concepts:
                concept_words = concept.name.lower().split()
                if any(word in lower_query for word in concept_words if len(word) > 3):
                    response = f"**{concept.name}**\n\n"
                    response += f"**What it is:** {concept.description}\n\n"
                    response += f"**Why it matters:** {concept.why_it_matters}\n\n"
                    response += f"📊 Your current mastery: **{concept.mastery}%** ({concept.status})\n\n"
                    response += f"**Next step:** {concept.recommended_action}"
                    return response, [f"Show resources for {concept.name}", "What should I learn next?", "Create a study plan"]
            
            # Generic "what" question - give overview
            response = f"Great question! Here's what I know about your **{profile.target_topic}** journey:\n\n"
            response += f"📊 **Overall Progress:** {round(sum(c.mastery for c in concepts) / len(concepts))}%\n"
            response += f"📚 **Key Concepts:** {', '.join(c.name for c in concepts[:4])}\n"
            response += f"🎯 **Your Goals:** {profile.goals[0] if profile.goals else 'Not set'}\n\n"
            response += "Can you be more specific about what you'd like to know?"
            return response, ["What should I learn next?", "Show my progress", "Explain a concept"]
        
        # Handle "how" questions
        if intent["question_word"] == "how":
            # Check if about a concept
            for concept in concepts:
                concept_words = concept.name.lower().split()
                if any(word in lower_query for word in concept_words if len(word) > 3):
                    response = f"**How to learn {concept.name}:**\n\n"
                    response += f"1. **Understand the basics:** {concept.description}\n\n"
                    response += f"2. **Why it matters:** {concept.why_it_matters}\n\n"
                    response += f"3. **Recommended approach:** {concept.recommended_action}\n\n"
                    response += f"📊 Your current level: {concept.mastery}% mastery"
                    return response, [f"Show resources for {concept.name}", "Create a study plan", "What's next?"]
            
            # General how question
            response = f"Here's how you can succeed with **{profile.target_topic}**:\n\n"
            response += f"**1. Follow your personalized path:**\n"
            for rec in top_recs[:2]:
                response += f"   • {rec.concept} ({rec.estimated_minutes} min)\n"
            response += f"\n**2. Use your preferred formats:**\n"
            response += f"   {', '.join(profile.preferred_formats)}\n\n"
            response += f"**3. Stay consistent:**\n"
            response += f"   {profile.weekly_hours} hours/week will get you there!"
            return response, ["Show my study plan", "What should I focus on?", "Show resources"]
        
        # Handle "why" questions
        if intent["question_word"] == "why":
            for concept in concepts:
                if concept.name.lower() in lower_query:
                    response = f"**Why learn {concept.name}?**\n\n"
                    response += f"{concept.why_it_matters}\n\n"
                    response += f"**In your context:** As a {profile.role}, this skill will help you {profile.desired_outcome.lower()}."
                    return response, [f"How do I learn {concept.name}?", "Show resources", "What's next after this?"]
            
            # General why question
            response = f"**Why {profile.target_topic}?**\n\n"
            response += f"Your stated goals:\n"
            for goal in profile.goals[:3]:
                response += f"• {goal}\n"
            response += f"\n**Your ultimate objective:** {profile.desired_outcome}"
            return response, ["How do I get started?", "Create a study plan", "Show my progress"]
        
        # Handle "can/could/should" questions
        if intent["question_word"] in ["can", "could", "should"]:
            response = f"Based on your current progress in **{profile.target_topic}**, here's my recommendation:\n\n"
            if top_recs:
                rec = top_recs[0]
                response += f"**Focus on:** {rec.concept}\n"
                response += f"**Why:** {rec.reason}\n"
                response += f"**Time needed:** ~{rec.estimated_minutes} minutes\n\n"
            if weak_concepts:
                response += f"⚠️ **Heads up:** You might want to strengthen **{weak_concepts[0].name}** first ({weak_concepts[0].mastery}% mastery)."
            return response, ["Tell me more", "Show resources", "Create a study plan"]
    
    # Final fallback - try to understand and provide helpful response
    overall_mastery = round(sum(c.mastery for c in concepts) / len(concepts))
    
    # Try to find any topic mentioned using flexible matching
    query_words = set(lower_query.split())
    best_concept_match = None
    best_match_score = 0
    
    for concept in concepts:
        concept_words = set(w.lower() for w in concept.name.split() if len(w) > 2)
        # Count matching words
        matches = len(query_words & concept_words)
        # Also check partial matches
        for qw in query_words:
            for cw in concept_words:
                if len(qw) > 3 and (qw in cw or cw in qw):
                    matches += 0.5
        if matches > best_match_score:
            best_match_score = matches
            best_concept_match = concept
    
    if best_concept_match and best_match_score >= 0.5:
        response = f"Let me tell you about **{best_concept_match.name}**:\n\n"
        response += f"📊 Your mastery: **{best_concept_match.mastery}%** ({best_concept_match.status})\n\n"
        response += f"**What it is:** {best_concept_match.description}\n\n"
        response += f"**Why it matters:** {best_concept_match.why_it_matters}\n\n"
        response += f"**Recommended action:** {best_concept_match.recommended_action}"
        return response, [f"Show resources for {best_concept_match.name}", "Create a study plan", "What should I learn next?"]
    
    # Check if asking a generic question - provide direct, helpful response
    if intent["is_question"]:
        response = f"Great question! Let me help you with your **{profile.target_topic}** learning.\n\n"
        if weak_concepts:
            response += f"**🎯 Priority Focus:** {weak_concepts[0].name} ({weak_concepts[0].mastery}% mastery)\n"
            response += f"   _{weak_concepts[0].recommended_action}_\n\n"
        if top_recs:
            response += f"**📚 Next Recommended Topic:** {top_recs[0].concept}\n"
            response += f"   _{top_recs[0].reason}_\n\n"
        response += "What specifically would you like to know? I can:\n"
        response += "• Explain any concept in detail\n"
        response += "• Recommend resources for learning\n"
        response += "• Create a personalized study plan"
        return response, ["What should I learn next?", "Show my weak areas", "Create a study plan"]
    
    # Simple statement or unclear input - give actionable response
    if weak_concepts:
        weak_focus = weak_concepts[0]
        response = f"I'm here to help! Based on your **{profile.target_topic}** progress ({overall_mastery}% mastery):\n\n"
        response += f"**🎯 Focus Area:** {weak_focus.name} ({weak_focus.mastery}%)\n"
        response += f"**💡 Tip:** {weak_focus.recommended_action}\n\n"
        response += "Try asking me things like:\n"
        response += f"• \"Explain {weak_focus.name}\"\n"
        response += "• \"What should I learn next?\"\n"
        response += "• \"Show me resources\""
        
        suggestions = [
            f"Explain {weak_focus.name}",
            "What should I learn next?",
            "Show me resources",
        ]
    elif top_recs:
        rec = top_recs[0]
        response = f"I'm here to help with **{profile.target_topic}**! ({overall_mastery}% mastery)\n\n"
        response += f"**📚 Recommended Next:** {rec.concept}\n"
        response += f"**Why:** {rec.reason}\n\n"
        response += "What would you like to do?\n"
        response += "• Learn about a specific topic\n"
        response += "• Get resource recommendations\n"
        response += "• Create a study plan"
        
        suggestions = [
            f"Explain {rec.concept}",
            "Show me resources",
            "Create a study plan",
        ]
    else:
        response = f"Great progress on **{profile.target_topic}**! You're at {overall_mastery}% mastery.\n\n"
        response += "What can I help you with?\n"
        response += "• **\"What should I learn next?\"** - Get recommendations\n"
        response += "• **\"Show my progress\"** - See your stats\n"
        response += "• **\"Create a study plan\"** - Get a structured path"
        
        suggestions = [
            "What should I learn next?",
            "Show my progress",
            "Create a study plan",
        ]
    
    return response, suggestions
