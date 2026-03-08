import json
import os
from pathlib import Path
from models import (
    LearnerData, LearnerProfile, SubtopicConfidence, LearningHistory,
    Recommendation, Concept, Scenario, Resource, ResourceSnippet, Progress
)

DATA_FILE = Path(__file__).parent / "user_data.json"

sample_learners: list[LearnerData] = [
    # LEARNER 1: Product Manager learning SQL
    LearnerData(
        profile=LearnerProfile(
            id="pm-sql",
            name="Sarah Chen",
            avatar="SC",
            target_topic="SQL for Product Analytics",
            proficiency_level="beginner",
            role="Product Manager",
            years_experience=4,
            background="MBA, strong in business strategy and user research. Limited technical background.",
            subtopic_confidence=[
                SubtopicConfidence(name="SELECT Basics", confidence=72, last_practiced="2026-03-05"),
                SubtopicConfidence(name="WHERE Clauses", confidence=65, last_practiced="2026-03-04"),
                SubtopicConfidence(name="JOINs", confidence=30, last_practiced="2026-03-01"),
                SubtopicConfidence(name="Aggregations", confidence=45, last_practiced="2026-03-03"),
                SubtopicConfidence(name="Subqueries", confidence=15),
                SubtopicConfidence(name="Window Functions", confidence=5),
                SubtopicConfidence(name="CTEs", confidence=10),
                SubtopicConfidence(name="Data Modeling", confidence=20),
            ],
            goals=["Query product data independently", "Build dashboards", "Reduce reliance on data team"],
            desired_outcome="Be able to answer any product question using SQL within 2 months",
            weekly_hours=5,
            deadline="2026-05-01",
            urgency="high",
            preferred_formats=["exercises", "videos", "projects"],
            preferred_difficulty="beginner",
        ),
        history=[
            LearningHistory(topic="SELECT Basics", completed=True, score=85, time_spent_minutes=45, revisit_count=1, skipped=False, engagement_level="high", date="2026-03-05"),
            LearningHistory(topic="WHERE Clauses", completed=True, score=72, time_spent_minutes=60, revisit_count=2, skipped=False, engagement_level="high", date="2026-03-04"),
            LearningHistory(topic="JOINs", completed=False, score=40, time_spent_minutes=90, revisit_count=3, skipped=False, engagement_level="medium", date="2026-03-01"),
            LearningHistory(topic="Aggregations", completed=False, score=55, time_spent_minutes=50, revisit_count=1, skipped=False, engagement_level="medium", date="2026-03-03"),
            LearningHistory(topic="Subqueries", completed=False, time_spent_minutes=10, revisit_count=0, skipped=True, engagement_level="low", date="2026-02-28"),
        ],
        recommendations=[
            Recommendation(id="r1", concept="JOINs", category="strengthen-weak", priority="critical", estimated_minutes=45, reason="You scored 40% on JOINs and revisited this 3 times. This is the #1 blocker for product analytics queries.", unlocks_next=["Subqueries", "Data Modeling"], confidence=95, completed=False),
            Recommendation(id="r2", concept="Aggregations", category="fill-prerequisite", priority="high", estimated_minutes=30, reason="Your aggregation score is 55%. Mastering GROUP BY is essential for building metrics dashboards.", unlocks_next=["Subqueries", "Window Functions"], confidence=88, completed=False),
            Recommendation(id="r3", concept="SELECT Basics", category="practice-application", priority="high", estimated_minutes=60, reason="You learn best through exercises and projects. Practicing with realistic product data will solidify your SELECT and WHERE skills.", unlocks_next=["WHERE Clauses", "Aggregations"], confidence=82, completed=False),
            Recommendation(id="r4", concept="Subqueries", category="advance-next-level", priority="medium", estimated_minutes=40, reason="You skipped this previously but it's essential for complex analytics. After strengthening JOINs, this becomes accessible.", unlocks_next=["CTEs", "Window Functions"], confidence=70, completed=False),
            Recommendation(id="r5", concept="WHERE Clauses", category="review-before-forgetting", priority="medium", estimated_minutes=15, reason="It's been 3 days since you practiced WHERE clauses. A quick review now prevents forgetting.", unlocks_next=["JOINs"], confidence=75, completed=False),
        ],
        concepts=[
            Concept(id="c1", name="SELECT Basics", mastery=72, status="learning", dependencies=[], description="Retrieving data from tables using SELECT statements.", why_it_matters="Foundation of all SQL queries.", recommended_action="Practice with product data tables.", x=100, y=200),
            Concept(id="c2", name="WHERE Clauses", mastery=65, status="learning", dependencies=["c1"], description="Filtering data with conditions.", why_it_matters="Essential for targeted data retrieval.", recommended_action="Review complex filter patterns.", x=250, y=150),
            Concept(id="c3", name="JOINs", mastery=30, status="weak", dependencies=["c1", "c2"], description="Combining data from multiple tables.", why_it_matters="Product data spans many tables — JOINs are critical.", recommended_action="Focus on INNER and LEFT JOINs first.", x=400, y=200),
            Concept(id="c4", name="Aggregations", mastery=45, status="weak", dependencies=["c1"], description="COUNT, SUM, AVG, MIN, MAX with GROUP BY.", why_it_matters="Powers all product metrics and KPIs.", recommended_action="Practice GROUP BY with real metrics.", x=250, y=300),
            Concept(id="c5", name="Subqueries", mastery=15, status="not-started", dependencies=["c3", "c4"], description="Queries nested within other queries.", why_it_matters="Enables complex multi-step analysis.", recommended_action="Start after mastering JOINs.", x=550, y=250),
            Concept(id="c6", name="Window Functions", mastery=5, status="not-started", dependencies=["c4", "c5"], description="ROW_NUMBER, RANK, LAG, LEAD for advanced analytics.", why_it_matters="Essential for cohort analysis and trends.", recommended_action="Not yet — build prerequisites first.", x=700, y=200),
            Concept(id="c7", name="CTEs", mastery=10, status="not-started", dependencies=["c5"], description="Common Table Expressions for readable complex queries.", why_it_matters="Makes complex queries maintainable.", recommended_action="Learn after subqueries.", x=700, y=350),
            Concept(id="c8", name="Data Modeling", mastery=20, status="not-started", dependencies=[], description="Understanding how data is structured in tables.", why_it_matters="Helps you know where to find data.", recommended_action="Study your product's schema.", x=100, y=350),
        ],
        scenarios=[
            Scenario(
                id="s1",
                title="Feature Adoption Analysis",
                difficulty="beginner",
                estimated_minutes=20,
                skills_tested=["SELECT Basics", "WHERE Clauses", "Aggregations"],
                description="""Your PM lead asks: 'How many users adopted our new onboarding flow last week?'

**Context:**
You have access to the following tables:
- `users` (id, name, email, created_at)
- `events` (id, user_id, event_name, event_date, properties)

The new onboarding flow triggers an event called 'onboarding_completed'.

**Task:**
Write a query to find the count of users who completed the new onboarding each day for the past 7 days (March 1-7, 2026).""",
                rubric=["Correct table selection", "Proper date filtering", "Accurate COUNT usage", "Clean output formatting"],
                starter_code="""-- Find daily count of users who completed onboarding
-- Date range: March 1-7, 2026

SELECT 
    -- Your code here
FROM events
WHERE 
    -- Your conditions here
""",
                hints=[
                    "Use the event_name column to filter for 'onboarding_completed'",
                    "Use DATE() function to extract the date from event_date",
                    "GROUP BY the date to get daily counts",
                    "Use BETWEEN for date range filtering: event_date BETWEEN '2026-03-01' AND '2026-03-07'"
                ],
                sample_solution="""SELECT 
    DATE(event_date) AS date,
    COUNT(DISTINCT user_id) AS users_completed
FROM events
WHERE 
    event_name = 'onboarding_completed'
    AND event_date BETWEEN '2026-03-01' AND '2026-03-07'
GROUP BY DATE(event_date)
ORDER BY date;""",
                expected_concepts=["SELECT Basics", "WHERE Clauses", "Aggregations"]
            ),
            Scenario(
                id="s2",
                title="Churn Cohort Investigation",
                difficulty="intermediate",
                estimated_minutes=35,
                skills_tested=["JOINs", "Aggregations", "WHERE Clauses"],
                description="""The VP of Product notices churn spiked in February. They need your help investigating.

**Context:**
You have access to the following tables:
- `users` (id, name, email, signup_date, plan_type, user_segment)
- `subscriptions` (id, user_id, status, start_date, cancelled_date)

User segments are: 'enterprise', 'mid-market', 'smb', 'individual'

**Task:**
Write a query to find the cancellation rate by user segment for users who cancelled in February 2026. Show both the total users and cancelled users per segment.""",
                rubric=["Correct JOIN type", "Proper segmentation", "Rate calculation", "Date range filtering"],
                starter_code="""-- Find cancellation rate by user segment for February 2026

SELECT 
    u.user_segment,
    -- Count total users and cancelled users
    -- Calculate cancellation rate
FROM users u
-- JOIN with subscriptions table
WHERE 
    -- Filter for February 2026 cancellations
GROUP BY u.user_segment
ORDER BY -- order by highest churn rate
""",
                hints=[
                    "Use LEFT JOIN to include all users even if they don't have a subscription record",
                    "Filter cancelled_date for February 2026: cancelled_date >= '2026-02-01' AND cancelled_date < '2026-03-01'",
                    "Use COUNT with CASE WHEN to count cancelled vs total users",
                    "Calculate rate as: (cancelled_count * 100.0 / total_count)"
                ],
                sample_solution="""SELECT 
    u.user_segment,
    COUNT(DISTINCT u.id) AS total_users,
    COUNT(DISTINCT CASE WHEN s.cancelled_date IS NOT NULL THEN u.id END) AS cancelled_users,
    ROUND(
        COUNT(DISTINCT CASE WHEN s.cancelled_date IS NOT NULL THEN u.id END) * 100.0 / 
        COUNT(DISTINCT u.id), 2
    ) AS cancellation_rate
FROM users u
LEFT JOIN subscriptions s ON u.id = s.user_id
    AND s.cancelled_date >= '2026-02-01' 
    AND s.cancelled_date < '2026-03-01'
GROUP BY u.user_segment
ORDER BY cancellation_rate DESC;""",
                expected_concepts=["JOINs", "Aggregations", "WHERE Clauses", "Subqueries"]
            ),
            Scenario(
                id="s3",
                title="Revenue Dashboard Query",
                difficulty="intermediate",
                estimated_minutes=30,
                skills_tested=["Aggregations", "JOINs", "SELECT Basics"],
                description="""Build the SQL behind a revenue dashboard showing monthly recurring revenue (MRR).

**Context:**
You have access to the following tables:
- `subscriptions` (id, user_id, plan_id, start_date, monthly_amount, status)
- `plans` (id, name, tier)

Plan tiers are: 'free', 'starter', 'professional', 'enterprise'

**Task:**
Write a query to show Monthly Recurring Revenue (MRR) grouped by plan tier for active subscriptions. Include the count of subscribers per tier.""",
                rubric=["Monthly grouping", "Plan tier breakdown", "Revenue summation", "Proper JOIN to plans table"],
                starter_code="""-- Calculate MRR by plan tier for active subscriptions

SELECT 
    -- Plan tier
    -- Count of subscribers
    -- Total MRR
FROM subscriptions s
-- JOIN with plans table
WHERE 
    -- Filter for active subscriptions only
GROUP BY 
    -- Group by tier
ORDER BY 
    -- Order by revenue
""",
                hints=[
                    "JOIN subscriptions with plans ON s.plan_id = p.id",
                    "Filter WHERE status = 'active' to get only active subscriptions",
                    "Use SUM(monthly_amount) to calculate total MRR per tier",
                    "Use COUNT(*) to get the number of subscribers"
                ],
                sample_solution="""SELECT 
    p.tier AS plan_tier,
    COUNT(*) AS subscriber_count,
    SUM(s.monthly_amount) AS monthly_revenue,
    ROUND(AVG(s.monthly_amount), 2) AS avg_revenue_per_user
FROM subscriptions s
INNER JOIN plans p ON s.plan_id = p.id
WHERE s.status = 'active'
GROUP BY p.tier
ORDER BY monthly_revenue DESC;""",
                expected_concepts=["JOINs", "Aggregations", "SELECT Basics", "WHERE Clauses"]
            ),
        ],
        resources=[
            Resource(id="res1", title="SQL Tutorial - Full Database Course for Beginners", type="video", url="https://www.youtube.com/watch?v=HXV3zeQKqGY", creator="freeCodeCamp", reason="Comprehensive 4-hour SQL course perfect for beginners — covers everything from basics to JOINs.", snippet=ResourceSnippet(timestamp_start="1:20:00", timestamp_end="1:45:00", description="JOINs explained with visual diagrams and practical examples")),
            Resource(id="res2", title="SQL JOINs Explained |¦| Joins in SQL |¦| SQL Tutorial", type="video", url="https://www.youtube.com/watch?v=9yeOJ0ZMUYw", creator="Socratica", reason="Clear 10-minute visual explanation of JOINs — matches your preference for video content.", snippet=ResourceSnippet(timestamp_start="2:30", timestamp_end="7:15", description="Visual Venn diagram explanation of INNER, LEFT, RIGHT and FULL JOIN")),
            Resource(id="res3", title="Mode SQL Tutorial", type="tutorial", url="https://mode.com/sql-tutorial/", creator="Mode Analytics", reason="Interactive SQL exercises with real datasets — great for hands-on learners."),
            Resource(id="res4", title="SQLBolt - Learn SQL with Interactive Exercises", type="tutorial", url="https://sqlbolt.com/", creator="SQLBolt", reason="Step-by-step interactive lessons that let you practice SQL directly in the browser."),
            Resource(id="res5", title="Learn SQL - Codecademy", type="course", url="https://www.codecademy.com/learn/learn-sql", creator="Codecademy", reason="Structured course with hands-on coding exercises — builds skills progressively."),
        ],
        progress=[
            Progress(date="2026-02-20", mastery=15, concepts_learned=0),
            Progress(date="2026-02-24", mastery=22, concepts_learned=1),
            Progress(date="2026-02-28", mastery=30, concepts_learned=1),
            Progress(date="2026-03-01", mastery=35, concepts_learned=2),
            Progress(date="2026-03-03", mastery=38, concepts_learned=2),
            Progress(date="2026-03-05", mastery=42, concepts_learned=2),
            Progress(date="2026-03-07", mastery=45, concepts_learned=2),
        ],
    ),

    # LEARNER 2: Software Engineer learning System Design
    LearnerData(
        profile=LearnerProfile(
            id="swe-sd",
            name="Marcus Johnson",
            avatar="MJ",
            target_topic="System Design for Senior Engineers",
            proficiency_level="intermediate",
            role="Software Engineer",
            years_experience=6,
            background="Strong in backend development, Python and Go. Built several microservices.",
            subtopic_confidence=[
                SubtopicConfidence(name="Load Balancing", confidence=80, last_practiced="2026-03-06"),
                SubtopicConfidence(name="Caching", confidence=70, last_practiced="2026-03-04"),
                SubtopicConfidence(name="Database Sharding", confidence=45, last_practiced="2026-02-28"),
                SubtopicConfidence(name="Message Queues", confidence=65, last_practiced="2026-03-02"),
                SubtopicConfidence(name="CAP Theorem", confidence=55),
                SubtopicConfidence(name="Microservices", confidence=75),
                SubtopicConfidence(name="API Gateway", confidence=60),
                SubtopicConfidence(name="Distributed Consensus", confidence=25),
            ],
            goals=["Pass system design interviews", "Design systems at scale", "Lead architecture discussions"],
            desired_outcome="Confidently design any system in a 45-min interview",
            weekly_hours=8,
            urgency="high",
            preferred_formats=["articles", "exercises", "projects"],
            preferred_difficulty="advanced",
        ),
        history=[
            LearningHistory(topic="Load Balancing", completed=True, score=88, time_spent_minutes=60, revisit_count=0, skipped=False, engagement_level="high", date="2026-03-06"),
            LearningHistory(topic="Caching", completed=True, score=75, time_spent_minutes=90, revisit_count=1, skipped=False, engagement_level="high", date="2026-03-04"),
            LearningHistory(topic="Database Sharding", completed=False, score=50, time_spent_minutes=120, revisit_count=3, skipped=False, engagement_level="medium", date="2026-02-28"),
            LearningHistory(topic="Message Queues", completed=True, score=70, time_spent_minutes=75, revisit_count=1, skipped=False, engagement_level="high", date="2026-03-02"),
            LearningHistory(topic="Distributed Consensus", completed=False, score=30, time_spent_minutes=45, revisit_count=2, skipped=False, engagement_level="low", date="2026-02-25"),
        ],
        recommendations=[
            Recommendation(id="r1", concept="Database Sharding", category="strengthen-weak", priority="critical", estimated_minutes=60, reason="You've revisited sharding 3 times with a 50% score. This is a common interview topic that needs focused practice.", unlocks_next=["Distributed Consensus", "CAP Theorem"], confidence=92, completed=False),
            Recommendation(id="r2", concept="CAP Theorem", category="fill-prerequisite", priority="high", estimated_minutes=45, reason="Understanding CAP is prerequisite for distributed system design discussions. Your confidence is at 55%.", unlocks_next=["Distributed Consensus"], confidence=88, completed=False),
            Recommendation(id="r3", concept="Load Balancing", category="practice-application", priority="high", estimated_minutes=90, reason="Classic interview problem that tests load balancing, caching, and database design — your strongest areas.", unlocks_next=["Caching", "API Gateway"], confidence=85, completed=False),
            Recommendation(id="r4", concept="Distributed Consensus", category="advance-next-level", priority="medium", estimated_minutes=75, reason="Your engagement was low last time. After CAP theorem, this will make more sense.", unlocks_next=["Microservices"], confidence=65, completed=False),
            Recommendation(id="r5", concept="Caching", category="review-before-forgetting", priority="medium", estimated_minutes=25, reason="You learned caching 3 days ago but cache invalidation is notoriously tricky. Quick review prevents gaps.", unlocks_next=["Database Sharding"], confidence=78, completed=False),
        ],
        concepts=[
            Concept(id="c1", name="Load Balancing", mastery=80, status="mastered", dependencies=[], description="Distributing traffic across servers.", why_it_matters="Foundation of scalable systems.", recommended_action="Solid — use in design exercises.", x=100, y=200),
            Concept(id="c2", name="Caching", mastery=70, status="learning", dependencies=["c1"], description="Storing frequently accessed data closer to users.", why_it_matters="Dramatically reduces latency and DB load.", recommended_action="Review invalidation strategies.", x=250, y=150),
            Concept(id="c3", name="Database Sharding", mastery=45, status="weak", dependencies=["c1"], description="Partitioning data across multiple databases.", why_it_matters="Critical for systems beyond single-DB scale.", recommended_action="Deep dive on partition strategies.", x=250, y=300),
            Concept(id="c4", name="Message Queues", mastery=65, status="learning", dependencies=["c1"], description="Async communication between services.", why_it_matters="Decouples services for reliability.", recommended_action="Practice with design scenarios.", x=400, y=150),
            Concept(id="c5", name="CAP Theorem", mastery=55, status="weak", dependencies=[], description="Consistency, Availability, Partition tolerance trade-offs.", why_it_matters="Framework for all distributed design decisions.", recommended_action="Study with real-world examples.", x=400, y=300),
            Concept(id="c6", name="Distributed Consensus", mastery=25, status="not-started", dependencies=["c5"], description="Raft, Paxos — agreement in distributed systems.", why_it_matters="Enables leader election and strong consistency.", recommended_action="Learn after CAP theorem.", x=550, y=300),
            Concept(id="c7", name="API Gateway", mastery=60, status="learning", dependencies=["c1", "c4"], description="Entry point for microservices architecture.", why_it_matters="Central to microservices design.", recommended_action="Practice in design exercises.", x=550, y=150),
            Concept(id="c8", name="Microservices", mastery=75, status="learning", dependencies=["c4", "c7"], description="Decomposing systems into independent services.", why_it_matters="Modern architecture pattern for scale.", recommended_action="Focus on trade-offs vs monolith.", x=700, y=200),
        ],
        scenarios=[
            Scenario(
                id="s1",
                title="Design a Chat Application",
                difficulty="advanced",
                estimated_minutes=45,
                skills_tested=["Message Queues", "Database Sharding", "Caching", "Load Balancing"],
                description="""Design a real-time chat system supporting 10M concurrent users.

**Requirements:**
- 1:1 and group chats (up to 500 members)
- Message delivery guarantees (at-least-once)
- Online/offline presence indicators
- Message history with search
- Read receipts

**Constraints:**
- 99.99% availability
- Message delivery latency < 100ms
- Support 10M concurrent WebSocket connections

**Your Task:**
Describe the high-level architecture, including key components, data flow, and scaling strategy.""",
                rubric=["WebSocket connection management", "Message ordering and delivery", "Horizontal scaling strategy", "Storage and retrieval design"],
                starter_code="""## Chat Application Architecture

### 1. High-Level Components
- 

### 2. Message Flow
1. User sends message:
   - 

### 3. Database Design
- Messages table:
- Conversations table:

### 4. Scaling Strategy
- WebSocket servers:
- Message delivery:

### 5. Handling Edge Cases
- User goes offline:
- Message ordering:
""",
                hints=[
                    "Consider using a message broker like Kafka or Redis Pub/Sub for reliable message delivery",
                    "WebSocket connections can be load-balanced using consistent hashing based on user_id",
                    "Use Cassandra or a similar database for message storage - it's optimized for write-heavy workloads",
                    "Presence can be tracked using Redis with TTL-based heartbeats"
                ],
                sample_solution="""## Chat Application Architecture

### 1. High-Level Components
- **API Gateway**: Routes HTTP requests, handles authentication
- **WebSocket Gateway**: Manages persistent connections, uses consistent hashing
- **Chat Service**: Business logic for messaging
- **Message Queue (Kafka)**: Reliable async message delivery
- **Cache (Redis)**: User sessions, presence, recent messages
- **Database (Cassandra)**: Message persistence, optimized for writes

### 2. Message Flow
1. User A sends message via WebSocket
2. WebSocket Gateway forwards to Chat Service
3. Chat Service validates, publishes to Kafka topic
4. Message Consumer processes message:
   - Stores in Cassandra
   - Updates Redis cache
   - Pushes to recipient's WebSocket server
5. Recipient's WebSocket server delivers to User B

### 3. Database Design
- Messages: partition by conversation_id, cluster by timestamp
- Conversations: user memberships, metadata
- Read status: track per user per conversation

### 4. Scaling Strategy
- WebSocket servers: horizontally scale, consistent hashing routes users
- Kafka partitions: partition by conversation_id for ordering
- Cassandra: multi-region replication for availability

### 5. Handling Edge Cases
- Offline users: store messages, deliver on reconnect via push notification
- Message ordering: use Kafka partition ordering + client-side sequence numbers""",
                expected_concepts=["Message Queues", "Database Sharding", "Caching", "Load Balancing", "API Gateway"]
            ),
            Scenario(
                id="s2",
                title="Design a Rate Limiter",
                difficulty="intermediate",
                estimated_minutes=30,
                skills_tested=["Caching", "API Gateway", "Distributed Consensus"],
                description="""Design a distributed rate limiter for an API gateway handling 100K requests/second.

**Requirements:**
- Per-user rate limits (e.g., 100 requests/minute)
- Per-endpoint rate limits (e.g., /api/search limited to 10 req/min)
- Global rate limits for system protection
- Return appropriate HTTP status codes (429 Too Many Requests)

**Constraints:**
- Sub-millisecond latency overhead
- Work across multiple API gateway instances
- Handle clock skew between servers

**Your Task:**
Describe the algorithm choice, data structures, and how to handle distributed synchronization.""",
                rubric=["Algorithm choice (token bucket/sliding window)", "Distributed synchronization", "Performance under load", "Edge cases handling"],
                starter_code="""## Rate Limiter Design

### 1. Algorithm Choice
- Algorithm:
- Why this choice:

### 2. Data Structures
- Storage:
- Key format:

### 3. Distributed Synchronization
- How to sync across instances:

### 4. Implementation Pseudocode
```
function isAllowed(user_id, endpoint):
    # Your logic here
```

### 5. Edge Cases
- Clock skew:
- Redis failure:
""",
                hints=[
                    "Token Bucket is great for allowing bursts; Sliding Window is more accurate but complex",
                    "Use Redis for centralized state - INCR with EXPIRE is atomic",
                    "Consider using Lua scripts in Redis for atomic read-modify-write operations",
                    "For high availability, consider local + remote rate limiting (fail-open on Redis errors)"
                ],
                sample_solution="""## Rate Limiter Design

### 1. Algorithm Choice
- **Sliding Window Counter** (hybrid approach)
- Why: Balances accuracy of sliding window with efficiency of fixed window
- Smoother rate limiting than fixed windows, less memory than sliding log

### 2. Data Structures
- Redis sorted sets OR simple counters with timestamps
- Key format: `ratelimit:{user_id}:{endpoint}:{window}`
- Example: `ratelimit:user123:/api/search:1709800800`

### 3. Distributed Synchronization
- Use Redis as single source of truth
- Lua script for atomic check-and-increment:
```lua
local current = redis.call('INCR', KEYS[1])
if current == 1 then redis.call('EXPIRE', KEYS[1], ARGV[1]) end
return current
```

### 4. Implementation Pseudocode
```python
def is_allowed(user_id, endpoint, limit, window_seconds):
    key = f"ratelimit:{user_id}:{endpoint}:{current_window()}"
    count = redis.incr_with_expire(key, window_seconds)
    if count > limit:
        return False, {"Retry-After": seconds_until_reset()}
    return True, {"X-RateLimit-Remaining": limit - count}
```

### 5. Edge Cases
- Clock skew: Use Redis server time (TIME command) not local time
- Redis failure: Fail-open with local in-memory fallback, log for monitoring
- Burst handling: Allow 10% burst above limit, hard cap at 120%""",
                expected_concepts=["Caching", "API Gateway", "CAP Theorem", "Distributed Consensus"]
            ),
        ],
        resources=[
            Resource(id="res1", title="Designing Data-Intensive Applications", type="book", url="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/", creator="Martin Kleppmann", reason="The definitive book on distributed systems — matches your advanced level."),
            Resource(id="res2", title="System Design Interview - Database Sharding", type="video", url="https://www.youtube.com/watch?v=5faMjKuB9bc", creator="Gaurav Sen", reason="Excellent system design walkthroughs for interview prep.", snippet=ResourceSnippet(timestamp_start="2:15", timestamp_end="9:40", description="Database sharding strategies and when to use each approach")),
            Resource(id="res3", title="CAP Theorem Revisited", type="article", url="https://robertgreiner.com/cap-theorem-revisited/", creator="Robert Greiner", reason="Clear, concise explanation of CAP trade-offs with real examples."),
            Resource(id="res4", title="System Design Primer", type="article", url="https://github.com/donnemartin/system-design-primer", creator="Donne Martin", reason="Comprehensive open-source guide covering all system design topics with diagrams."),
            Resource(id="res5", title="ByteByteGo System Design", type="video", url="https://www.youtube.com/watch?v=UF9Ez_qpFWk", creator="ByteByteGo", reason="Visual system design explanations perfect for interview preparation.", snippet=ResourceSnippet(timestamp_start="0:00", timestamp_end="8:00", description="How to approach any system design interview question")),
        ],
        progress=[
            Progress(date="2026-02-15", mastery=40, concepts_learned=2),
            Progress(date="2026-02-20", mastery=48, concepts_learned=3),
            Progress(date="2026-02-25", mastery=52, concepts_learned=3),
            Progress(date="2026-03-01", mastery=58, concepts_learned=4),
            Progress(date="2026-03-04", mastery=62, concepts_learned=5),
            Progress(date="2026-03-07", mastery=65, concepts_learned=5),
        ],
    ),

    # LEARNER 3: Finance Analyst learning Python
    LearnerData(
        profile=LearnerProfile(
            id="fa-py",
            name="Priya Sharma",
            avatar="PS",
            target_topic="Python for Financial Analysis",
            proficiency_level="beginner",
            role="Financial Analyst",
            years_experience=3,
            background="Strong Excel skills, VBA macros, financial modeling. No programming experience beyond VBA.",
            subtopic_confidence=[
                SubtopicConfidence(name="Variables & Types", confidence=80),
                SubtopicConfidence(name="Control Flow", confidence=60),
                SubtopicConfidence(name="Functions", confidence=40),
                SubtopicConfidence(name="Pandas", confidence=25),
                SubtopicConfidence(name="Visualization", confidence=15),
                SubtopicConfidence(name="File I/O", confidence=35),
                SubtopicConfidence(name="NumPy", confidence=10),
                SubtopicConfidence(name="Financial Libraries", confidence=5),
            ],
            goals=["Automate Excel workflows", "Build financial models in Python", "Create data visualizations"],
            desired_outcome="Replace key Excel workflows with Python scripts",
            weekly_hours=6,
            urgency="medium",
            preferred_formats=["projects", "videos", "exercises"],
            preferred_difficulty="beginner",
        ),
        history=[
            LearningHistory(topic="Variables & Types", completed=True, score=90, time_spent_minutes=30, revisit_count=0, skipped=False, engagement_level="high", date="2026-03-05"),
            LearningHistory(topic="Control Flow", completed=True, score=68, time_spent_minutes=55, revisit_count=1, skipped=False, engagement_level="medium", date="2026-03-03"),
            LearningHistory(topic="Functions", completed=False, score=45, time_spent_minutes=70, revisit_count=2, skipped=False, engagement_level="medium", date="2026-03-01"),
            LearningHistory(topic="Pandas", completed=False, time_spent_minutes=15, revisit_count=0, skipped=True, engagement_level="low", date="2026-02-28"),
        ],
        recommendations=[
            Recommendation(id="r1", concept="Functions", category="strengthen-weak", priority="critical", estimated_minutes=40, reason="You scored 45% on functions and revisited twice. Functions are essential for building reusable financial tools.", unlocks_next=["Pandas", "NumPy"], confidence=93, completed=False),
            Recommendation(id="r2", concept="File I/O", category="job-relevance", priority="high", estimated_minutes=50, reason="As a financial analyst with strong Excel skills, reading/writing files is essential for automating workflows.", unlocks_next=["Pandas"], confidence=90, completed=False),
            Recommendation(id="r3", concept="Pandas", category="advance-next-level", priority="high", estimated_minutes=60, reason="You skipped Pandas before. After solidifying functions, Pandas will feel like 'Excel on steroids.'", unlocks_next=["Visualization", "Financial Libraries"], confidence=78, completed=False),
            Recommendation(id="r4", concept="NumPy", category="fill-prerequisite", priority="medium", estimated_minutes=25, reason="NumPy powers all numerical operations in Python. Builds on your functions knowledge.", unlocks_next=["Financial Libraries"], confidence=82, completed=False),
            Recommendation(id="r5", concept="Control Flow", category="review-before-forgetting", priority="low", estimated_minutes=15, reason="Your score was 68% — a quick review will strengthen this before building on it.", unlocks_next=["Functions"], confidence=70, completed=False),
        ],
        concepts=[
            Concept(id="c1", name="Variables & Types", mastery=80, status="mastered", dependencies=[], description="Python data types and variable assignment.", why_it_matters="Everything in Python starts here.", recommended_action="Solid foundation — move forward.", x=100, y=200),
            Concept(id="c2", name="Control Flow", mastery=60, status="learning", dependencies=["c1"], description="If/else, loops, and iteration.", why_it_matters="Controls logic in every script.", recommended_action="Quick review recommended.", x=250, y=150),
            Concept(id="c3", name="Functions", mastery=40, status="weak", dependencies=["c1", "c2"], description="Defining reusable code blocks.", why_it_matters="Essential for building tools and automation.", recommended_action="Priority focus area.", x=400, y=200),
            Concept(id="c4", name="File I/O", mastery=35, status="weak", dependencies=["c1"], description="Reading and writing files (CSV, Excel).", why_it_matters="You'll read financial data from files constantly.", recommended_action="Learn alongside Pandas.", x=250, y=300),
            Concept(id="c5", name="Pandas", mastery=25, status="not-started", dependencies=["c3", "c4"], description="Data manipulation library — Python's Excel.", why_it_matters="The core tool for financial data in Python.", recommended_action="Start after functions mastery.", x=550, y=250),
            Concept(id="c6", name="NumPy", mastery=10, status="not-started", dependencies=["c3"], description="Numerical computing library.", why_it_matters="Powers financial calculations.", recommended_action="Learn basics alongside Pandas.", x=550, y=100),
            Concept(id="c7", name="Visualization", mastery=15, status="not-started", dependencies=["c5"], description="Matplotlib, Seaborn for charts.", why_it_matters="Create reports and dashboards.", recommended_action="After Pandas basics.", x=700, y=250),
            Concept(id="c8", name="Financial Libraries", mastery=5, status="not-started", dependencies=["c5", "c6"], description="yfinance, quantlib, financial modeling.", why_it_matters="Domain-specific tools for your work.", recommended_action="Final destination — build up to this.", x=700, y=150),
        ],
        scenarios=[
            Scenario(
                id="s1",
                title="Automate Monthly Report",
                difficulty="beginner",
                estimated_minutes=25,
                skills_tested=["Functions", "File I/O", "Control Flow"],
                description="""Your manager sends you 4 CSV files monthly. Write a Python script to automate the report generation.

**Input Files:**
- `sales_week1.csv`, `sales_week2.csv`, `sales_week3.csv`, `sales_week4.csv`
- Each has columns: `date`, `product`, `revenue`, `cost`

**Required Output:**
1. Total revenue for the month
2. Average cost per transaction
3. Profit margin percentage
4. Top 3 products by revenue

**Your Task:**
Complete the Python script below to generate the monthly summary.""",
                rubric=["File reading", "Calculation accuracy", "Output formatting", "Function usage"],
                starter_code="""import csv

def read_csv_file(filename):
    \"\"\"Read a CSV file and return list of dictionaries\"\"\"
    # Your code here
    pass

def calculate_metrics(all_data):
    \"\"\"Calculate total revenue, avg cost, and margin\"\"\"
    # Your code here
    pass

def get_top_products(all_data, n=3):
    \"\"\"Return top n products by revenue\"\"\"
    # Your code here
    pass

def main():
    files = ['sales_week1.csv', 'sales_week2.csv', 
             'sales_week3.csv', 'sales_week4.csv']
    
    # Read all files
    all_data = []
    for f in files:
        # Your code here
        pass
    
    # Calculate and print metrics
    # Your code here

if __name__ == '__main__':
    main()
""",
                hints=[
                    "Use csv.DictReader to read CSV files - it automatically uses the header row as keys",
                    "Convert revenue and cost to float when reading: float(row['revenue'])",
                    "Use a dictionary to aggregate revenue by product for top products",
                    "Profit margin = ((revenue - cost) / revenue) * 100"
                ],
                sample_solution="""import csv
from collections import defaultdict

def read_csv_file(filename):
    \"\"\"Read a CSV file and return list of dictionaries\"\"\"
    with open(filename, 'r') as f:
        reader = csv.DictReader(f)
        return [row for row in reader]

def calculate_metrics(all_data):
    \"\"\"Calculate total revenue, avg cost, and margin\"\"\"
    total_revenue = sum(float(row['revenue']) for row in all_data)
    total_cost = sum(float(row['cost']) for row in all_data)
    avg_cost = total_cost / len(all_data)
    margin = ((total_revenue - total_cost) / total_revenue) * 100
    return total_revenue, avg_cost, margin

def get_top_products(all_data, n=3):
    \"\"\"Return top n products by revenue\"\"\"
    product_revenue = defaultdict(float)
    for row in all_data:
        product_revenue[row['product']] += float(row['revenue'])
    sorted_products = sorted(product_revenue.items(), 
                            key=lambda x: x[1], reverse=True)
    return sorted_products[:n]

def main():
    files = ['sales_week1.csv', 'sales_week2.csv', 
             'sales_week3.csv', 'sales_week4.csv']
    
    all_data = []
    for f in files:
        all_data.extend(read_csv_file(f))
    
    revenue, avg_cost, margin = calculate_metrics(all_data)
    top_products = get_top_products(all_data)
    
    print(f\"Monthly Report\")
    print(f\"=\" * 30)
    print(f\"Total Revenue: ${revenue:,.2f}\")
    print(f\"Avg Cost/Transaction: ${avg_cost:.2f}\")
    print(f\"Profit Margin: {margin:.1f}%\")
    print(f\"\\nTop Products:\")
    for product, rev in top_products:
        print(f\"  - {product}: ${rev:,.2f}\")

if __name__ == '__main__':
    main()
""",
                expected_concepts=["Functions", "File I/O", "Control Flow", "Variables & Types"]
            ),
            Scenario(
                id="s2",
                title="Portfolio Analysis Script",
                difficulty="intermediate",
                estimated_minutes=40,
                skills_tested=["Pandas", "Functions", "NumPy"],
                description="""Given a CSV of stock trades, analyze portfolio performance.

**Input File:** `trades.csv`
- Columns: `date`, `symbol`, `action` (BUY/SELL), `quantity`, `price`

**Required Analysis:**
1. Current holdings (shares owned per stock)
2. Total invested amount
3. Return percentage per stock (assume current prices provided)
4. Best and worst performing stocks

**Current Prices (for calculating returns):**
AAPL: $185, MSFT: $420, GOOGL: $175, AMZN: $195

**Your Task:**
Use Pandas to analyze the portfolio and generate a performance report.""",
                rubric=["Data loading", "Grouped calculations", "Sorting and filtering", "Clean output"],
                starter_code="""import pandas as pd

# Current market prices
CURRENT_PRICES = {
    'AAPL': 185,
    'MSFT': 420,
    'GOOGL': 175,
    'AMZN': 195
}

def load_trades(filename):
    \"\"\"Load trades from CSV\"\"\"
    # Your code here
    pass

def calculate_holdings(df):
    \"\"\"Calculate current holdings per symbol\"\"\"
    # Hint: BUY adds shares, SELL removes shares
    # Your code here
    pass

def calculate_returns(holdings, current_prices):
    \"\"\"Calculate return % per stock\"\"\"
    # Your code here
    pass

def main():
    df = load_trades('trades.csv')
    
    # Your analysis code here
    
if __name__ == '__main__':
    main()
""",
                hints=[
                    "Use pd.read_csv() to load the file, parse_dates=['date'] to parse dates",
                    "For holdings: multiply quantity by 1 for BUY, -1 for SELL, then groupby symbol and sum",
                    "Calculate cost basis: sum(quantity * price) for BUY transactions per symbol",
                    "Return % = ((current_value - cost_basis) / cost_basis) * 100"
                ],
                sample_solution="""import pandas as pd

CURRENT_PRICES = {
    'AAPL': 185,
    'MSFT': 420,
    'GOOGL': 175,
    'AMZN': 195
}

def load_trades(filename):
    \"\"\"Load trades from CSV\"\"\"
    return pd.read_csv(filename, parse_dates=['date'])

def calculate_holdings(df):
    \"\"\"Calculate current holdings per symbol\"\"\"
    df['signed_qty'] = df.apply(
        lambda x: x['quantity'] if x['action'] == 'BUY' else -x['quantity'], 
        axis=1
    )
    return df.groupby('symbol')['signed_qty'].sum()

def calculate_cost_basis(df):
    \"\"\"Calculate total cost basis per symbol\"\"\"
    buys = df[df['action'] == 'BUY'].copy()
    buys['cost'] = buys['quantity'] * buys['price']
    return buys.groupby('symbol')['cost'].sum()

def calculate_returns(holdings, cost_basis, current_prices):
    \"\"\"Calculate return % per stock\"\"\"
    results = []
    for symbol in holdings.index:
        shares = holdings[symbol]
        cost = cost_basis.get(symbol, 0)
        current_value = shares * current_prices.get(symbol, 0)
        return_pct = ((current_value - cost) / cost * 100) if cost > 0 else 0
        results.append({
            'symbol': symbol,
            'shares': shares,
            'cost_basis': cost,
            'current_value': current_value,
            'return_pct': return_pct
        })
    return pd.DataFrame(results)

def main():
    df = load_trades('trades.csv')
    holdings = calculate_holdings(df)
    cost_basis = calculate_cost_basis(df)
    
    returns_df = calculate_returns(holdings, cost_basis, CURRENT_PRICES)
    returns_df = returns_df.sort_values('return_pct', ascending=False)
    
    print(\"Portfolio Analysis Report\")
    print(\"=\" * 50)
    print(f\"\\nTotal Invested: ${returns_df['cost_basis'].sum():,.2f}\")
    print(f\"Current Value: ${returns_df['current_value'].sum():,.2f}\")
    
    print(\"\\nPerformance by Stock:\")
    for _, row in returns_df.iterrows():
        print(f\"  {row['symbol']}: {row['return_pct']:+.1f}%\")
    
    print(f\"\\nBest: {returns_df.iloc[0]['symbol']} ({returns_df.iloc[0]['return_pct']:+.1f}%)\")
    print(f\"Worst: {returns_df.iloc[-1]['symbol']} ({returns_df.iloc[-1]['return_pct']:+.1f}%)\")

if __name__ == '__main__':
    main()
""",
                expected_concepts=["Pandas", "Functions", "NumPy", "File I/O"]
            ),
        ],
        resources=[
            Resource(id="res1", title="Python for Finance - Analyze Big Financial Data", type="book", url="https://www.oreilly.com/library/view/python-for-finance/9781492024323/", creator="Yves Hilpisch", reason="Written specifically for finance professionals transitioning to Python."),
            Resource(id="res2", title="Python Pandas Tutorial for Beginners", type="video", url="https://www.youtube.com/watch?v=vmEHCJofslg", creator="Programming with Mosh", reason="Clear, beginner-friendly Pandas tutorial that builds on your Excel knowledge.", snippet=ResourceSnippet(timestamp_start="10:30", timestamp_end="18:45", description="DataFrames explained — think of them as Excel spreadsheets in Python")),
            Resource(id="res3", title="10 Minutes to Pandas", type="tutorial", url="https://pandas.pydata.org/docs/user_guide/10min.html", creator="Pandas Team", reason="Quick official overview — great starting point for Pandas basics."),
            Resource(id="res4", title="Python for Everybody - Full Course", type="video", url="https://www.youtube.com/watch?v=8DvywoWv6fI", creator="freeCodeCamp", reason="Comprehensive Python course perfect for beginners with no programming background.", snippet=ResourceSnippet(timestamp_start="2:30:00", timestamp_end="3:00:00", description="Functions and reusable code — your current focus area")),
            Resource(id="res5", title="Automate the Boring Stuff with Python", type="book", url="https://automatetheboringstuff.com/", creator="Al Sweigart", reason="Free online book focused on practical automation — directly applicable to your Excel workflow goals."),
        ],
        progress=[
            Progress(date="2026-02-18", mastery=10, concepts_learned=0),
            Progress(date="2026-02-22", mastery=20, concepts_learned=1),
            Progress(date="2026-02-26", mastery=30, concepts_learned=1),
            Progress(date="2026-03-01", mastery=38, concepts_learned=2),
            Progress(date="2026-03-05", mastery=42, concepts_learned=2),
            Progress(date="2026-03-07", mastery=44, concepts_learned=2),
        ],
    ),
]


def save_data():
    """Save current learner data to JSON file for persistence."""
    try:
        data = [learner.model_dump() for learner in sample_learners]
        with open(DATA_FILE, 'w') as f:
            json.dump(data, f, indent=2)
    except Exception as e:
        print(f"Warning: Could not save data: {e}")


def load_data():
    """Load learner data from JSON file if it exists."""
    global sample_learners
    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, 'r') as f:
                data = json.load(f)
            loaded_learners = []
            for learner_data in data:
                learner = LearnerData(
                    profile=LearnerProfile(**{
                        **learner_data['profile'],
                        'subtopic_confidence': [
                            SubtopicConfidence(**s) for s in learner_data['profile']['subtopic_confidence']
                        ]
                    }),
                    history=[LearningHistory(**h) for h in learner_data['history']],
                    recommendations=[Recommendation(**r) for r in learner_data['recommendations']],
                    concepts=[Concept(**c) for c in learner_data['concepts']],
                    scenarios=[Scenario(**s) for s in learner_data['scenarios']],
                    resources=[
                        Resource(**{
                            **r,
                            'snippet': ResourceSnippet(**r['snippet']) if r.get('snippet') else None
                        }) for r in learner_data['resources']
                    ],
                    progress=[Progress(**p) for p in learner_data['progress']],
                )
                loaded_learners.append(learner)
            sample_learners = loaded_learners
            print(f"✅ Loaded {len(sample_learners)} learners from {DATA_FILE}")
        except Exception as e:
            print(f"Warning: Could not load data from {DATA_FILE}: {e}")
            print("Using default sample data")


def get_learner_by_id(learner_id: str) -> LearnerData | None:
    for learner in sample_learners:
        if learner.profile.id == learner_id:
            return learner
    return None


def get_all_learners() -> list[LearnerData]:
    return sample_learners


def update_learner(learner_id: str, updated_learner: LearnerData) -> bool:
    """Update a learner and persist changes."""
    global sample_learners
    for i, learner in enumerate(sample_learners):
        if learner.profile.id == learner_id:
            sample_learners[i] = updated_learner
            save_data()
            return True
    return False


CATEGORY_LABELS = {
    "fill-prerequisite": "Fill Prerequisite",
    "strengthen-weak": "Strengthen Weak Area",
    "practice-application": "Practice Application",
    "advance-next-level": "Advance to Next Level",
    "review-before-forgetting": "Review Before Forgetting",
    "job-relevance": "Job Relevance",
}


def get_category_label(category: str) -> str:
    return CATEGORY_LABELS.get(category, category)


# Load persisted data on module import
load_data()
