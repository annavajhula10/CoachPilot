import { useLearner } from '@/context/LearnerContext';
import { motion } from 'framer-motion';
import { Badge } from '@/components/ui/badge';
import { Progress } from '@/components/ui/progress';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Tooltip, TooltipContent, TooltipTrigger } from '@/components/ui/tooltip';
import {
  CheckCircle2, Circle, Clock, TrendingUp, Target, Brain,
  Lightbulb, ArrowRight, Flame, AlertTriangle, BookCheck, Briefcase, RotateCcw
} from 'lucide-react';
import { getCategoryLabel, getCategoryColor, getPriorityColor } from '@/data/sampleData';
import { Area, AreaChart, ResponsiveContainer, XAxis, YAxis, CartesianGrid } from 'recharts';
import { ChartContainer, ChartTooltip, ChartTooltipContent } from '@/components/ui/chart';

const categoryIcons: Record<string, typeof Brain> = {
  'fill-prerequisite': AlertTriangle,
  'strengthen-weak': Flame,
  'practice-application': Briefcase,
  'advance-next-level': TrendingUp,
  'review-before-forgetting': RotateCcw,
  'job-relevance': BookCheck,
};

export default function Dashboard() {
  const { currentLearner, toggleRecommendationComplete } = useLearner();
  const { profile, recommendations, progress, concepts } = currentLearner;

  const masteredCount = concepts.filter(c => c.status === 'mastered').length;
  const weakCount = concepts.filter(c => c.status === 'weak').length;
  const overallMastery = Math.round(concepts.reduce((sum, c) => sum + c.mastery, 0) / concepts.length);
  const completedRecs = recommendations.filter(r => r.completed).length;

  return (
    <div className="p-6 max-w-7xl mx-auto space-y-6">
      {/* Header */}
      <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }}>
        <h1 className="text-2xl font-bold mb-1">
          Welcome back, {profile.name.split(' ')[0]} 👋
        </h1>
        <p className="text-muted-foreground">
          Learning <span className="text-primary font-medium">{profile.targetTopic}</span> · {profile.proficiencyLevel} level
        </p>
      </motion.div>

      {/* Stats */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        {[
          { label: 'Overall Mastery', value: `${overallMastery}%`, icon: Target, color: 'text-primary' },
          { label: 'Concepts Mastered', value: `${masteredCount}/${concepts.length}`, icon: CheckCircle2, color: 'text-success' },
          { label: 'Weak Areas', value: String(weakCount), icon: AlertTriangle, color: 'text-warning' },
          { label: 'Weekly Goal', value: `${profile.weeklyHours}h`, icon: Clock, color: 'text-info' },
        ].map((stat, i) => (
          <motion.div key={i} initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.05 }}>
            <Card className="bg-card border-border shadow-card">
              <CardContent className="p-4">
                <div className="flex items-center justify-between mb-2">
                  <span className="text-xs text-muted-foreground uppercase tracking-wider">{stat.label}</span>
                  <stat.icon className={`h-4 w-4 ${stat.color}`} />
                </div>
                <p className="text-2xl font-bold">{stat.value}</p>
              </CardContent>
            </Card>
          </motion.div>
        ))}
      </div>

      <div className="grid lg:grid-cols-3 gap-6">
        {/* Recommendations */}
        <div className="lg:col-span-2 space-y-4">
          <div className="flex items-center gap-2">
            <Lightbulb className="h-5 w-5 text-primary" />
            <h2 className="text-lg font-semibold">What You Should Learn Next</h2>
          </div>

          {recommendations.map((rec, i) => {
            const CatIcon = categoryIcons[rec.category] || Brain;
            return (
              <motion.div
                key={rec.id}
                initial={{ opacity: 0, x: -10 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: i * 0.06 }}
              >
                <Card className={`bg-card border-border shadow-card transition-all hover:border-primary/20 ${rec.completed ? 'opacity-60' : ''}`}>
                  <CardContent className="p-4">
                    <div className="flex items-start gap-3">
                      <button onClick={() => toggleRecommendationComplete(rec.id)} className="mt-1 flex-shrink-0">
                        {rec.completed ? (
                          <CheckCircle2 className="h-5 w-5 text-success" />
                        ) : (
                          <Circle className="h-5 w-5 text-muted-foreground hover:text-primary transition-colors" />
                        )}
                      </button>
                      <div className="flex-1 min-w-0">
                        <div className="flex flex-wrap items-center gap-2 mb-1">
                          <h3 className={`font-semibold ${rec.completed ? 'line-through text-muted-foreground' : ''}`}>{rec.concept}</h3>
                          <span className={`inline-flex items-center gap-1 text-xs px-2 py-0.5 rounded-full ${getPriorityColor(rec.priority)}`}>
                            {rec.priority}
                          </span>
                          <span className={`inline-flex items-center gap-1 text-xs px-2 py-0.5 rounded-full ${getCategoryColor(rec.category)}`}>
                            <CatIcon className="h-3 w-3" />
                            {getCategoryLabel(rec.category)}
                          </span>
                        </div>
                        <p className="text-sm text-muted-foreground mb-2">{rec.reason}</p>
                        <div className="flex flex-wrap items-center gap-4 text-xs text-muted-foreground">
                          <span className="flex items-center gap-1"><Clock className="h-3 w-3" />{rec.estimatedMinutes} min</span>
                          <Tooltip>
                            <TooltipTrigger asChild>
                              <span className="flex items-center gap-1 cursor-help">
                                <Brain className="h-3 w-3" />{rec.confidence}% confidence
                              </span>
                            </TooltipTrigger>
                            <TooltipContent>
                              <p>How confident the system is that this is the right next step</p>
                            </TooltipContent>
                          </Tooltip>
                          {rec.unlocksNext.length > 0 && (
                            <span className="flex items-center gap-1">
                              <ArrowRight className="h-3 w-3" />
                              Unlocks: {rec.unlocksNext.join(', ')}
                            </span>
                          )}
                        </div>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              </motion.div>
            );
          })}
        </div>

        {/* Right sidebar */}
        <div className="space-y-4">
          {/* Progress chart */}
          <Card className="bg-card border-border shadow-card">
            <CardHeader className="pb-2">
              <CardTitle className="text-sm font-medium flex items-center gap-2">
                <TrendingUp className="h-4 w-4 text-primary" />
                Mastery Over Time
              </CardTitle>
            </CardHeader>
            <CardContent>
              <ChartContainer config={{ mastery: { label: 'Mastery', color: 'hsl(var(--primary))' } }} className="h-40 w-full">
                <AreaChart data={progress}>
                  <defs>
                    <linearGradient id="masteryGrad" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="0%" stopColor="hsl(var(--primary))" stopOpacity={0.3} />
                      <stop offset="100%" stopColor="hsl(var(--primary))" stopOpacity={0} />
                    </linearGradient>
                  </defs>
                  <XAxis dataKey="date" tick={false} axisLine={false} />
                  <YAxis domain={[0, 100]} tick={false} axisLine={false} />
                  <ChartTooltip content={<ChartTooltipContent />} />
                  <Area type="monotone" dataKey="mastery" stroke="hsl(var(--primary))" fill="url(#masteryGrad)" strokeWidth={2} />
                </AreaChart>
              </ChartContainer>
            </CardContent>
          </Card>

          {/* Subtopic confidence */}
          <Card className="bg-card border-border shadow-card">
            <CardHeader className="pb-2">
              <CardTitle className="text-sm font-medium">Skill Confidence</CardTitle>
            </CardHeader>
            <CardContent className="space-y-3">
              {profile.subtopicConfidence.slice(0, 6).map((sub) => (
                <div key={sub.name}>
                  <div className="flex justify-between text-xs mb-1">
                    <span className="text-muted-foreground">{sub.name}</span>
                    <span className="font-medium">{sub.confidence}%</span>
                  </div>
                  <Progress value={sub.confidence} className="h-1.5" />
                </div>
              ))}
            </CardContent>
          </Card>

          {/* Goals */}
          <Card className="bg-card border-border shadow-card">
            <CardHeader className="pb-2">
              <CardTitle className="text-sm font-medium flex items-center gap-2">
                <Target className="h-4 w-4 text-primary" />
                Goals
              </CardTitle>
            </CardHeader>
            <CardContent>
              <ul className="space-y-2">
                {profile.goals.map((goal, i) => (
                  <li key={i} className="text-sm text-muted-foreground flex items-start gap-2">
                    <ArrowRight className="h-3 w-3 mt-1 text-primary flex-shrink-0" />
                    {goal}
                  </li>
                ))}
              </ul>
              {profile.deadline && (
                <p className="mt-3 text-xs text-warning flex items-center gap-1">
                  <Clock className="h-3 w-3" />
                  Deadline: {profile.deadline}
                </p>
              )}
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}
