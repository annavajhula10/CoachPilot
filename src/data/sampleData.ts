import { LearnerData } from '@/types/learner';

export const sampleLearners: LearnerData[] = [
  // ===== LEARNER 1: Product Manager learning SQL =====
  {
    profile: {
      id: 'pm-sql',
      name: 'Sarah Chen',
      avatar: 'SC',
      targetTopic: 'SQL for Product Analytics',
      proficiencyLevel: 'beginner',
      role: 'Product Manager',
      yearsExperience: 4,
      background: 'MBA, strong in business strategy and user research. Limited technical background.',
      subtopicConfidence: [
        { name: 'SELECT Basics', confidence: 72, lastPracticed: '2026-03-05' },
        { name: 'WHERE Clauses', confidence: 65, lastPracticed: '2026-03-04' },
        { name: 'JOINs', confidence: 30, lastPracticed: '2026-03-01' },
        { name: 'Aggregations', confidence: 45, lastPracticed: '2026-03-03' },
        { name: 'Subqueries', confidence: 15 },
        { name: 'Window Functions', confidence: 5 },
        { name: 'CTEs', confidence: 10 },
        { name: 'Data Modeling', confidence: 20 },
      ],
      goals: ['Query product data independently', 'Build dashboards', 'Reduce reliance on data team'],
      desiredOutcome: 'Be able to answer any product question using SQL within 2 months',
      weeklyHours: 5,
      deadline: '2026-05-01',
      urgency: 'high',
      preferredFormats: ['exercises', 'videos', 'projects'],
      preferredDifficulty: 'beginner',
    },
    history: [
      { topic: 'SELECT Basics', completed: true, score: 85, timeSpentMinutes: 45, revisitCount: 1, skipped: false, engagementLevel: 'high', date: '2026-03-05' },
      { topic: 'WHERE Clauses', completed: true, score: 72, timeSpentMinutes: 60, revisitCount: 2, skipped: false, engagementLevel: 'high', date: '2026-03-04' },
      { topic: 'JOINs', completed: false, score: 40, timeSpentMinutes: 90, revisitCount: 3, skipped: false, engagementLevel: 'medium', date: '2026-03-01' },
      { topic: 'Aggregations', completed: false, score: 55, timeSpentMinutes: 50, revisitCount: 1, skipped: false, engagementLevel: 'medium', date: '2026-03-03' },
      { topic: 'Subqueries', completed: false, timeSpentMinutes: 10, revisitCount: 0, skipped: true, engagementLevel: 'low', date: '2026-02-28' },
    ],
    recommendations: [
      { id: 'r1', concept: 'JOINs — Multi-table Queries', category: 'strengthen-weak', priority: 'critical', estimatedMinutes: 45, reason: 'You scored 40% on JOINs and revisited this 3 times. This is the #1 blocker for product analytics queries.', unlocksNext: ['Subqueries', 'Complex Reporting'], confidence: 95, completed: false },
      { id: 'r2', concept: 'GROUP BY & Aggregations', category: 'fill-prerequisite', priority: 'high', estimatedMinutes: 30, reason: 'Your aggregation score is 55%. Mastering GROUP BY is essential for building metrics dashboards.', unlocksNext: ['HAVING', 'Window Functions'], confidence: 88, completed: false },
      { id: 'r3', concept: 'Real Product Metrics Query Project', category: 'practice-application', priority: 'high', estimatedMinutes: 60, reason: 'You learn best through exercises and projects. Practicing with realistic product data will solidify your SELECT and WHERE skills.', unlocksNext: ['Dashboard Building'], confidence: 82, completed: false },
      { id: 'r4', concept: 'Subqueries Introduction', category: 'advance-next-level', priority: 'medium', estimatedMinutes: 40, reason: 'You skipped this previously but it\'s essential for complex analytics. After strengthening JOINs, this becomes accessible.', unlocksNext: ['CTEs', 'Advanced Analytics'], confidence: 70, completed: false },
      { id: 'r5', concept: 'WHERE Clause Patterns Review', category: 'review-before-forgetting', priority: 'medium', estimatedMinutes: 15, reason: 'It\'s been 3 days since you practiced WHERE clauses. A quick review now prevents forgetting.', unlocksNext: [], confidence: 75, completed: false },
    ],
    concepts: [
      { id: 'c1', name: 'SELECT Basics', mastery: 72, status: 'learning', dependencies: [], description: 'Retrieving data from tables using SELECT statements.', whyItMatters: 'Foundation of all SQL queries.', recommendedAction: 'Practice with product data tables.', x: 100, y: 200 },
      { id: 'c2', name: 'WHERE Clauses', mastery: 65, status: 'learning', dependencies: ['c1'], description: 'Filtering data with conditions.', whyItMatters: 'Essential for targeted data retrieval.', recommendedAction: 'Review complex filter patterns.', x: 250, y: 150 },
      { id: 'c3', name: 'JOINs', mastery: 30, status: 'weak', dependencies: ['c1', 'c2'], description: 'Combining data from multiple tables.', whyItMatters: 'Product data spans many tables — JOINs are critical.', recommendedAction: 'Focus on INNER and LEFT JOINs first.', x: 400, y: 200 },
      { id: 'c4', name: 'Aggregations', mastery: 45, status: 'weak', dependencies: ['c1'], description: 'COUNT, SUM, AVG, MIN, MAX with GROUP BY.', whyItMatters: 'Powers all product metrics and KPIs.', recommendedAction: 'Practice GROUP BY with real metrics.', x: 250, y: 300 },
      { id: 'c5', name: 'Subqueries', mastery: 15, status: 'not-started', dependencies: ['c3', 'c4'], description: 'Queries nested within other queries.', whyItMatters: 'Enables complex multi-step analysis.', recommendedAction: 'Start after mastering JOINs.', x: 550, y: 250 },
      { id: 'c6', name: 'Window Functions', mastery: 5, status: 'not-started', dependencies: ['c4', 'c5'], description: 'ROW_NUMBER, RANK, LAG, LEAD for advanced analytics.', whyItMatters: 'Essential for cohort analysis and trends.', recommendedAction: 'Not yet — build prerequisites first.', x: 700, y: 200 },
      { id: 'c7', name: 'CTEs', mastery: 10, status: 'not-started', dependencies: ['c5'], description: 'Common Table Expressions for readable complex queries.', whyItMatters: 'Makes complex queries maintainable.', recommendedAction: 'Learn after subqueries.', x: 700, y: 350 },
      { id: 'c8', name: 'Data Modeling', mastery: 20, status: 'not-started', dependencies: [], description: 'Understanding how data is structured in tables.', whyItMatters: 'Helps you know where to find data.', recommendedAction: 'Study your product\'s schema.', x: 100, y: 350 },
    ],
    scenarios: [
      { id: 's1', title: 'Feature Adoption Analysis', difficulty: 'beginner', estimatedMinutes: 20, skillsTested: ['SELECT', 'WHERE', 'COUNT'], description: 'Your PM lead asks: "How many users adopted our new onboarding flow last week?" Write a query to find daily active users who completed the new onboarding, filtered by date range.', rubric: ['Correct table selection', 'Proper date filtering', 'Accurate COUNT usage', 'Clean output formatting'] },
      { id: 's2', title: 'Churn Cohort Investigation', difficulty: 'intermediate', estimatedMinutes: 35, skillsTested: ['JOINs', 'Aggregations', 'WHERE'], description: 'The VP of Product notices churn spiked in February. Write a query joining the users table with the subscriptions table to identify which user segments had the highest cancellation rate.', rubric: ['Correct JOIN type', 'Proper segmentation', 'Rate calculation', 'Date range filtering'] },
      { id: 's3', title: 'Revenue Dashboard Query', difficulty: 'intermediate', estimatedMinutes: 30, skillsTested: ['GROUP BY', 'SUM', 'JOINs'], description: 'Build the SQL behind a revenue dashboard: monthly recurring revenue by plan tier, with month-over-month growth rates.', rubric: ['Monthly grouping', 'Plan tier breakdown', 'Growth calculation', 'Proper JOIN to plans table'] },
    ],
    resources: [
      { id: 'res1', title: 'SQL for Product Managers', type: 'course', url: 'https://example.com/sql-pm', creator: 'DataCamp', reason: 'Specifically designed for PMs — uses product analytics examples you\'ll relate to.' },
      { id: 'res2', title: 'Understanding JOINs Visually', type: 'video', url: 'https://youtube.com/example1', creator: 'TechWithTim', reason: 'Visual explanation of JOINs — matches your preference for video content.', snippet: { timestampStart: '4:32', timestampEnd: '8:15', description: 'Visual Venn diagram explanation of INNER vs LEFT JOIN with real data examples' } },
      { id: 'res3', title: 'Mode Analytics SQL Tutorial', type: 'tutorial', url: 'https://mode.com/sql-tutorial', creator: 'Mode Analytics', reason: 'Interactive SQL exercises with real datasets — great for hands-on learners.' },
      { id: 'res4', title: 'The Art of PostgreSQL', type: 'book', url: 'https://example.com/art-of-pg', creator: 'Dimitri Fontaine', reason: 'Deep reference for when you want to understand SQL beyond the basics.' },
      { id: 'res5', title: 'SQL Window Functions Explained', type: 'video', url: 'https://youtube.com/example2', creator: 'Programming with Mosh', reason: 'Clear walkthrough for when you\'re ready for window functions.', snippet: { timestampStart: '12:00', timestampEnd: '18:30', description: 'ROW_NUMBER and RANK examples applied to real analytics scenarios' } },
    ],
    progress: [
      { date: '2026-02-20', mastery: 15, conceptsLearned: 0 },
      { date: '2026-02-24', mastery: 22, conceptsLearned: 1 },
      { date: '2026-02-28', mastery: 30, conceptsLearned: 1 },
      { date: '2026-03-01', mastery: 35, conceptsLearned: 2 },
      { date: '2026-03-03', mastery: 38, conceptsLearned: 2 },
      { date: '2026-03-05', mastery: 42, conceptsLearned: 2 },
      { date: '2026-03-07', mastery: 45, conceptsLearned: 2 },
    ],
  },

  // ===== LEARNER 2: Software Engineer learning System Design =====
  {
    profile: {
      id: 'swe-sd',
      name: 'Marcus Johnson',
      avatar: 'MJ',
      targetTopic: 'System Design for Senior Engineers',
      proficiencyLevel: 'intermediate',
      role: 'Software Engineer',
      yearsExperience: 6,
      background: 'Strong in backend development, Python and Go. Built several microservices.',
      subtopicConfidence: [
        { name: 'Load Balancing', confidence: 80, lastPracticed: '2026-03-06' },
        { name: 'Caching Strategies', confidence: 70, lastPracticed: '2026-03-04' },
        { name: 'Database Sharding', confidence: 45, lastPracticed: '2026-02-28' },
        { name: 'Message Queues', confidence: 65, lastPracticed: '2026-03-02' },
        { name: 'CAP Theorem', confidence: 55 },
        { name: 'Microservices Patterns', confidence: 75 },
        { name: 'API Gateway Design', confidence: 60 },
        { name: 'Distributed Consensus', confidence: 25 },
      ],
      goals: ['Pass system design interviews', 'Design systems at scale', 'Lead architecture discussions'],
      desiredOutcome: 'Confidently design any system in a 45-min interview',
      weeklyHours: 8,
      urgency: 'high',
      preferredFormats: ['articles', 'exercises', 'projects'],
      preferredDifficulty: 'advanced',
    },
    history: [
      { topic: 'Load Balancing', completed: true, score: 88, timeSpentMinutes: 60, revisitCount: 0, skipped: false, engagementLevel: 'high', date: '2026-03-06' },
      { topic: 'Caching', completed: true, score: 75, timeSpentMinutes: 90, revisitCount: 1, skipped: false, engagementLevel: 'high', date: '2026-03-04' },
      { topic: 'Database Sharding', completed: false, score: 50, timeSpentMinutes: 120, revisitCount: 3, skipped: false, engagementLevel: 'medium', date: '2026-02-28' },
      { topic: 'Message Queues', completed: true, score: 70, timeSpentMinutes: 75, revisitCount: 1, skipped: false, engagementLevel: 'high', date: '2026-03-02' },
      { topic: 'Distributed Consensus', completed: false, score: 30, timeSpentMinutes: 45, revisitCount: 2, skipped: false, engagementLevel: 'low', date: '2026-02-25' },
    ],
    recommendations: [
      { id: 'r1', concept: 'Database Sharding Deep Dive', category: 'strengthen-weak', priority: 'critical', estimatedMinutes: 60, reason: 'You\'ve revisited sharding 3 times with a 50% score. This is a common interview topic that needs focused practice.', unlocksNext: ['Distributed Databases', 'Data Partitioning'], confidence: 92, completed: false },
      { id: 'r2', concept: 'CAP Theorem & Trade-offs', category: 'fill-prerequisite', priority: 'high', estimatedMinutes: 45, reason: 'Understanding CAP is prerequisite for distributed system design discussions. Your confidence is at 55%.', unlocksNext: ['Distributed Consensus', 'Consistency Models'], confidence: 88, completed: false },
      { id: 'r3', concept: 'Design a URL Shortener', category: 'practice-application', priority: 'high', estimatedMinutes: 90, reason: 'Classic interview problem that tests load balancing, caching, and database design — your strongest areas.', unlocksNext: ['Rate Limiting', 'Analytics Pipeline'], confidence: 85, completed: false },
      { id: 'r4', concept: 'Distributed Consensus (Raft/Paxos)', category: 'advance-next-level', priority: 'medium', estimatedMinutes: 75, reason: 'Your engagement was low last time. After CAP theorem, this will make more sense.', unlocksNext: ['Leader Election', 'Distributed Transactions'], confidence: 65, completed: false },
      { id: 'r5', concept: 'Caching Invalidation Patterns', category: 'review-before-forgetting', priority: 'medium', estimatedMinutes: 25, reason: 'You learned caching 3 days ago but cache invalidation is notoriously tricky. Quick review prevents gaps.', unlocksNext: [], confidence: 78, completed: false },
    ],
    concepts: [
      { id: 'c1', name: 'Load Balancing', mastery: 80, status: 'mastered', dependencies: [], description: 'Distributing traffic across servers.', whyItMatters: 'Foundation of scalable systems.', recommendedAction: 'Solid — use in design exercises.', x: 100, y: 200 },
      { id: 'c2', name: 'Caching', mastery: 70, status: 'learning', dependencies: ['c1'], description: 'Storing frequently accessed data closer to users.', whyItMatters: 'Dramatically reduces latency and DB load.', recommendedAction: 'Review invalidation strategies.', x: 250, y: 150 },
      { id: 'c3', name: 'Database Sharding', mastery: 45, status: 'weak', dependencies: ['c1'], description: 'Partitioning data across multiple databases.', whyItMatters: 'Critical for systems beyond single-DB scale.', recommendedAction: 'Deep dive on partition strategies.', x: 250, y: 300 },
      { id: 'c4', name: 'Message Queues', mastery: 65, status: 'learning', dependencies: ['c1'], description: 'Async communication between services.', whyItMatters: 'Decouples services for reliability.', recommendedAction: 'Practice with design scenarios.', x: 400, y: 150 },
      { id: 'c5', name: 'CAP Theorem', mastery: 55, status: 'weak', dependencies: [], description: 'Consistency, Availability, Partition tolerance trade-offs.', whyItMatters: 'Framework for all distributed design decisions.', recommendedAction: 'Study with real-world examples.', x: 400, y: 300 },
      { id: 'c6', name: 'Distributed Consensus', mastery: 25, status: 'not-started', dependencies: ['c5'], description: 'Raft, Paxos — agreement in distributed systems.', whyItMatters: 'Enables leader election and strong consistency.', recommendedAction: 'Learn after CAP theorem.', x: 550, y: 300 },
      { id: 'c7', name: 'API Gateway', mastery: 60, status: 'learning', dependencies: ['c1', 'c4'], description: 'Entry point for microservices architecture.', whyItMatters: 'Central to microservices design.', recommendedAction: 'Practice in design exercises.', x: 550, y: 150 },
      { id: 'c8', name: 'Microservices', mastery: 75, status: 'learning', dependencies: ['c4', 'c7'], description: 'Decomposing systems into independent services.', whyItMatters: 'Modern architecture pattern for scale.', recommendedAction: 'Focus on trade-offs vs monolith.', x: 700, y: 200 },
    ],
    scenarios: [
      { id: 's1', title: 'Design a Chat Application', difficulty: 'advanced', estimatedMinutes: 45, skillsTested: ['WebSockets', 'Message Queues', 'Database Design', 'Caching'], description: 'Design a real-time chat system supporting 10M concurrent users. Cover message delivery guarantees, presence indicators, and message history.', rubric: ['WebSocket connection management', 'Message ordering and delivery', 'Horizontal scaling strategy', 'Storage and retrieval design'] },
      { id: 's2', title: 'Design a Rate Limiter', difficulty: 'intermediate', estimatedMinutes: 30, skillsTested: ['Caching', 'Algorithm Design', 'Distributed Systems'], description: 'Design a distributed rate limiter for an API gateway handling 100K requests/second. Support per-user and per-endpoint limits.', rubric: ['Algorithm choice (token bucket/sliding window)', 'Distributed synchronization', 'Performance under load', 'Edge cases handling'] },
    ],
    resources: [
      { id: 'res1', title: 'Designing Data-Intensive Applications', type: 'book', url: 'https://example.com/ddia', creator: 'Martin Kleppmann', reason: 'The definitive book on distributed systems — matches your advanced level.' },
      { id: 'res2', title: 'System Design Interview Guide', type: 'video', url: 'https://youtube.com/example3', creator: 'Gaurav Sen', reason: 'Excellent system design walkthroughs for interview prep.', snippet: { timestampStart: '2:15', timestampEnd: '9:40', description: 'Database sharding strategies and when to use each approach' } },
      { id: 'res3', title: 'CAP Theorem Explained', type: 'article', url: 'https://example.com/cap', creator: 'Martin Fowler', reason: 'Clear, authoritative explanation of CAP trade-offs with real examples.' },
    ],
    progress: [
      { date: '2026-02-15', mastery: 40, conceptsLearned: 2 },
      { date: '2026-02-20', mastery: 48, conceptsLearned: 3 },
      { date: '2026-02-25', mastery: 52, conceptsLearned: 3 },
      { date: '2026-03-01', mastery: 58, conceptsLearned: 4 },
      { date: '2026-03-04', mastery: 62, conceptsLearned: 5 },
      { date: '2026-03-07', mastery: 65, conceptsLearned: 5 },
    ],
  },

  // ===== LEARNER 3: Finance Analyst learning Python =====
  {
    profile: {
      id: 'fa-py',
      name: 'Priya Sharma',
      avatar: 'PS',
      targetTopic: 'Python for Financial Analysis',
      proficiencyLevel: 'beginner',
      role: 'Financial Analyst',
      yearsExperience: 3,
      background: 'Strong Excel skills, VBA macros, financial modeling. No programming experience beyond VBA.',
      subtopicConfidence: [
        { name: 'Variables & Types', confidence: 80 },
        { name: 'Control Flow', confidence: 60 },
        { name: 'Functions', confidence: 40 },
        { name: 'Pandas Basics', confidence: 25 },
        { name: 'Data Visualization', confidence: 15 },
        { name: 'File I/O', confidence: 35 },
        { name: 'NumPy', confidence: 10 },
        { name: 'Financial Libraries', confidence: 5 },
      ],
      goals: ['Automate Excel workflows', 'Build financial models in Python', 'Create data visualizations'],
      desiredOutcome: 'Replace key Excel workflows with Python scripts',
      weeklyHours: 6,
      urgency: 'medium',
      preferredFormats: ['projects', 'videos', 'exercises'],
      preferredDifficulty: 'beginner',
    },
    history: [
      { topic: 'Variables & Types', completed: true, score: 90, timeSpentMinutes: 30, revisitCount: 0, skipped: false, engagementLevel: 'high', date: '2026-03-05' },
      { topic: 'Control Flow', completed: true, score: 68, timeSpentMinutes: 55, revisitCount: 1, skipped: false, engagementLevel: 'medium', date: '2026-03-03' },
      { topic: 'Functions', completed: false, score: 45, timeSpentMinutes: 70, revisitCount: 2, skipped: false, engagementLevel: 'medium', date: '2026-03-01' },
      { topic: 'Pandas', completed: false, timeSpentMinutes: 15, revisitCount: 0, skipped: true, engagementLevel: 'low', date: '2026-02-28' },
    ],
    recommendations: [
      { id: 'r1', concept: 'Functions & Reusable Code', category: 'strengthen-weak', priority: 'critical', estimatedMinutes: 40, reason: 'You scored 45% on functions and revisited twice. Functions are essential for building reusable financial tools.', unlocksNext: ['Classes', 'Pandas Operations'], confidence: 93, completed: false },
      { id: 'r2', concept: 'Excel to Python Translation', category: 'job-relevance', priority: 'high', estimatedMinutes: 50, reason: 'As a financial analyst with strong Excel skills, translating familiar formulas to Python accelerates your learning.', unlocksNext: ['Pandas', 'Automation Scripts'], confidence: 90, completed: false },
      { id: 'r3', concept: 'Pandas DataFrame Basics', category: 'advance-next-level', priority: 'high', estimatedMinutes: 60, reason: 'You skipped Pandas before. After solidifying functions, Pandas will feel like "Excel on steroids."', unlocksNext: ['Data Cleaning', 'Financial Analysis', 'Visualization'], confidence: 78, completed: false },
      { id: 'r4', concept: 'List Comprehensions', category: 'fill-prerequisite', priority: 'medium', estimatedMinutes: 25, reason: 'A Python pattern used heavily in data work. Builds on your control flow knowledge.', unlocksNext: ['Pandas Operations', 'Data Processing'], confidence: 82, completed: false },
      { id: 'r5', concept: 'Control Flow Review', category: 'review-before-forgetting', priority: 'low', estimatedMinutes: 15, reason: 'Your score was 68% — a quick review will strengthen this before building on it.', unlocksNext: [], confidence: 70, completed: false },
    ],
    concepts: [
      { id: 'c1', name: 'Variables & Types', mastery: 80, status: 'mastered', dependencies: [], description: 'Python data types and variable assignment.', whyItMatters: 'Everything in Python starts here.', recommendedAction: 'Solid foundation — move forward.', x: 100, y: 200 },
      { id: 'c2', name: 'Control Flow', mastery: 60, status: 'learning', dependencies: ['c1'], description: 'If/else, loops, and iteration.', whyItMatters: 'Controls logic in every script.', recommendedAction: 'Quick review recommended.', x: 250, y: 150 },
      { id: 'c3', name: 'Functions', mastery: 40, status: 'weak', dependencies: ['c1', 'c2'], description: 'Defining reusable code blocks.', whyItMatters: 'Essential for building tools and automation.', recommendedAction: 'Priority focus area.', x: 400, y: 200 },
      { id: 'c4', name: 'File I/O', mastery: 35, status: 'weak', dependencies: ['c1'], description: 'Reading and writing files (CSV, Excel).', whyItMatters: 'You\'ll read financial data from files constantly.', recommendedAction: 'Learn alongside Pandas.', x: 250, y: 300 },
      { id: 'c5', name: 'Pandas', mastery: 25, status: 'not-started', dependencies: ['c3', 'c4'], description: 'Data manipulation library — Python\'s Excel.', whyItMatters: 'The core tool for financial data in Python.', recommendedAction: 'Start after functions mastery.', x: 550, y: 250 },
      { id: 'c6', name: 'NumPy', mastery: 10, status: 'not-started', dependencies: ['c3'], description: 'Numerical computing library.', whyItMatters: 'Powers financial calculations.', recommendedAction: 'Learn basics alongside Pandas.', x: 550, y: 100 },
      { id: 'c7', name: 'Visualization', mastery: 15, status: 'not-started', dependencies: ['c5'], description: 'Matplotlib, Seaborn for charts.', whyItMatters: 'Create reports and dashboards.', recommendedAction: 'After Pandas basics.', x: 700, y: 250 },
      { id: 'c8', name: 'Financial Libraries', mastery: 5, status: 'not-started', dependencies: ['c5', 'c6'], description: 'yfinance, quantlib, financial modeling.', whyItMatters: 'Domain-specific tools for your work.', recommendedAction: 'Final destination — build up to this.', x: 700, y: 150 },
    ],
    scenarios: [
      { id: 's1', title: 'Automate Monthly Report', difficulty: 'beginner', estimatedMinutes: 25, skillsTested: ['Functions', 'File I/O', 'String Formatting'], description: 'Your manager sends you 4 CSV files monthly. Write a Python script that reads them, calculates key metrics (total revenue, avg cost, margin), and outputs a summary.', rubric: ['File reading', 'Calculation accuracy', 'Output formatting', 'Function usage'] },
      { id: 's2', title: 'Portfolio Analysis Script', difficulty: 'intermediate', estimatedMinutes: 40, skillsTested: ['Pandas', 'Functions', 'Data Manipulation'], description: 'Given a CSV of stock trades, calculate portfolio value, returns by stock, and identify the best/worst performers over the last quarter.', rubric: ['Data loading', 'Grouped calculations', 'Sorting and filtering', 'Clean output'] },
    ],
    resources: [
      { id: 'res1', title: 'Python for Finance', type: 'book', url: 'https://example.com/py-finance', creator: 'Yves Hilpisch', reason: 'Written specifically for finance professionals transitioning to Python.' },
      { id: 'res2', title: 'Excel vs Python for Finance', type: 'video', url: 'https://youtube.com/example4', creator: 'Corey Schafer', reason: 'Side-by-side comparison that leverages your Excel expertise.', snippet: { timestampStart: '5:20', timestampEnd: '11:45', description: 'VLOOKUP vs Pandas merge — exact parallel to what you already know' } },
      { id: 'res3', title: 'Pandas in 10 Minutes', type: 'tutorial', url: 'https://pandas.pydata.org/docs/user_guide/10min.html', creator: 'Pandas Team', reason: 'Quick official overview — great starting point for Pandas basics.' },
    ],
    progress: [
      { date: '2026-02-18', mastery: 10, conceptsLearned: 0 },
      { date: '2026-02-22', mastery: 20, conceptsLearned: 1 },
      { date: '2026-02-26', mastery: 30, conceptsLearned: 1 },
      { date: '2026-03-01', mastery: 38, conceptsLearned: 2 },
      { date: '2026-03-05', mastery: 42, conceptsLearned: 2 },
      { date: '2026-03-07', mastery: 44, conceptsLearned: 2 },
    ],
  },
];

export const getCategoryLabel = (cat: string): string => {
  const labels: Record<string, string> = {
    'fill-prerequisite': 'Fill Prerequisite',
    'strengthen-weak': 'Strengthen Weak Area',
    'practice-application': 'Practice Application',
    'advance-next-level': 'Advance to Next Level',
    'review-before-forgetting': 'Review Before Forgetting',
    'job-relevance': 'Job Relevance',
  };
  return labels[cat] || cat;
};

export const getCategoryColor = (cat: string): string => {
  const colors: Record<string, string> = {
    'fill-prerequisite': 'bg-info/20 text-info',
    'strengthen-weak': 'bg-destructive/20 text-destructive',
    'practice-application': 'bg-success/20 text-success',
    'advance-next-level': 'bg-accent/20 text-accent',
    'review-before-forgetting': 'bg-warning/20 text-warning',
    'job-relevance': 'bg-primary/20 text-primary',
  };
  return colors[cat] || 'bg-muted text-muted-foreground';
};

export const getPriorityColor = (priority: string): string => {
  const colors: Record<string, string> = {
    'critical': 'bg-destructive/20 text-destructive',
    'high': 'bg-warning/20 text-warning',
    'medium': 'bg-info/20 text-info',
    'low': 'bg-muted text-muted-foreground',
  };
  return colors[priority] || 'bg-muted text-muted-foreground';
};
