import { useLearner } from '@/context/LearnerContext';
import { motion } from 'framer-motion';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Progress } from '@/components/ui/progress';
import { BarChart3, TrendingUp, Target, Flame, Brain } from 'lucide-react';
import { Area, AreaChart, Bar, BarChart, ResponsiveContainer, XAxis, YAxis, CartesianGrid, Cell } from 'recharts';
import { ChartContainer, ChartTooltip, ChartTooltipContent } from '@/components/ui/chart';

export default function Analytics() {
  const { currentLearner } = useLearner();
  const { progress, concepts, recommendations, profile } = currentLearner;

  const masteredCount = concepts.filter(c => c.status === 'mastered').length;
  const learningCount = concepts.filter(c => c.status === 'learning').length;
  const weakCount = concepts.filter(c => c.status === 'weak').length;
  const notStarted = concepts.filter(c => c.status === 'not-started').length;
  const overallMastery = Math.round(concepts.reduce((s, c) => s + c.mastery, 0) / concepts.length);
  const completedRecs = recommendations.filter(r => r.completed).length;

  const subtopicData = profile.subtopicConfidence.map(s => ({
    name: s.name.length > 12 ? s.name.slice(0, 12) + '…' : s.name,
    confidence: s.confidence,
  }));

  const strongest = [...profile.subtopicConfidence].sort((a, b) => b.confidence - a.confidence).slice(0, 3);
  const weakest = [...profile.subtopicConfidence].sort((a, b) => a.confidence - b.confidence).slice(0, 3);

  const readiness = Math.min(100, Math.round(overallMastery * 1.2));

  return (
    <div className="p-6 max-w-7xl mx-auto space-y-6">
      <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }}>
        <h1 className="text-2xl font-bold mb-1 flex items-center gap-2">
          <BarChart3 className="h-6 w-6 text-primary" />
          Analytics & Progress
        </h1>
        <p className="text-muted-foreground">Track your learning journey</p>
      </motion.div>

      {/* Top stats */}
      <div className="grid grid-cols-2 lg:grid-cols-5 gap-4">
        {[
          { label: 'Overall Mastery', value: `${overallMastery}%` },
          { label: 'Mastered', value: String(masteredCount) },
          { label: 'In Progress', value: String(learningCount) },
          { label: 'Weak Areas', value: String(weakCount) },
          { label: 'Goal Readiness', value: `${readiness}%` },
        ].map((s, i) => (
          <Card key={i} className="bg-card border-border shadow-card">
            <CardContent className="p-4 text-center">
              <p className="text-xs text-muted-foreground mb-1">{s.label}</p>
              <p className="text-2xl font-bold">{s.value}</p>
            </CardContent>
          </Card>
        ))}
      </div>

      <div className="grid lg:grid-cols-2 gap-6">
        {/* Mastery over time */}
        <Card className="bg-card border-border shadow-card">
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium flex items-center gap-2">
              <TrendingUp className="h-4 w-4 text-primary" />
              Mastery Over Time
            </CardTitle>
          </CardHeader>
          <CardContent>
            <ChartContainer config={{ mastery: { label: 'Mastery %', color: 'hsl(var(--primary))' } }} className="h-52 w-full">
              <AreaChart data={progress}>
                <defs>
                  <linearGradient id="aGrad" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stopColor="hsl(var(--primary))" stopOpacity={0.3} />
                    <stop offset="100%" stopColor="hsl(var(--primary))" stopOpacity={0} />
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="hsl(var(--border))" />
                <XAxis dataKey="date" tick={{ fontSize: 10, fill: 'hsl(var(--muted-foreground))' }} axisLine={false} />
                <YAxis domain={[0, 100]} tick={{ fontSize: 10, fill: 'hsl(var(--muted-foreground))' }} axisLine={false} />
                <ChartTooltip content={<ChartTooltipContent />} />
                <Area type="monotone" dataKey="mastery" stroke="hsl(var(--primary))" fill="url(#aGrad)" strokeWidth={2} />
              </AreaChart>
            </ChartContainer>
          </CardContent>
        </Card>

        {/* Confidence by subtopic */}
        <Card className="bg-card border-border shadow-card">
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium flex items-center gap-2">
              <Brain className="h-4 w-4 text-primary" />
              Confidence by Subtopic
            </CardTitle>
          </CardHeader>
          <CardContent>
            <ChartContainer config={{ confidence: { label: 'Confidence', color: 'hsl(var(--primary))' } }} className="h-52 w-full">
              <BarChart data={subtopicData}>
                <CartesianGrid strokeDasharray="3 3" stroke="hsl(var(--border))" />
                <XAxis dataKey="name" tick={{ fontSize: 9, fill: 'hsl(var(--muted-foreground))' }} axisLine={false} />
                <YAxis domain={[0, 100]} tick={{ fontSize: 10, fill: 'hsl(var(--muted-foreground))' }} axisLine={false} />
                <ChartTooltip content={<ChartTooltipContent />} />
                <Bar dataKey="confidence" radius={[4, 4, 0, 0]}>
                  {subtopicData.map((entry, i) => (
                    <Cell key={i} fill={entry.confidence > 60 ? 'hsl(var(--success))' : entry.confidence > 35 ? 'hsl(var(--warning))' : 'hsl(var(--destructive))'} />
                  ))}
                </Bar>
              </BarChart>
            </ChartContainer>
          </CardContent>
        </Card>
      </div>

      <div className="grid lg:grid-cols-2 gap-6">
        {/* Strongest */}
        <Card className="bg-card border-border shadow-card">
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium flex items-center gap-2">
              <Flame className="h-4 w-4 text-success" />
              Strongest Areas
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            {strongest.map(s => (
              <div key={s.name}>
                <div className="flex justify-between text-sm mb-1">
                  <span>{s.name}</span>
                  <span className="text-success font-medium">{s.confidence}%</span>
                </div>
                <Progress value={s.confidence} className="h-1.5" />
              </div>
            ))}
          </CardContent>
        </Card>

        {/* Weakest */}
        <Card className="bg-card border-border shadow-card">
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium flex items-center gap-2">
              <Target className="h-4 w-4 text-warning" />
              Areas Needing Work
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            {weakest.map(s => (
              <div key={s.name}>
                <div className="flex justify-between text-sm mb-1">
                  <span>{s.name}</span>
                  <span className="text-warning font-medium">{s.confidence}%</span>
                </div>
                <Progress value={s.confidence} className="h-1.5" />
              </div>
            ))}
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
