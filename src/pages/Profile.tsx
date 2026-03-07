import { useLearner } from '@/context/LearnerContext';
import { motion } from 'framer-motion';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Progress } from '@/components/ui/progress';
import { UserCircle, Target, Clock, BookOpen, Briefcase, Calendar, Gauge } from 'lucide-react';

export default function Profile() {
  const { currentLearner } = useLearner();
  const { profile, history } = currentLearner;

  return (
    <div className="p-6 max-w-5xl mx-auto space-y-6">
      <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }}>
        <h1 className="text-2xl font-bold mb-1 flex items-center gap-2">
          <UserCircle className="h-6 w-6 text-primary" />
          Learner Profile
        </h1>
        <p className="text-muted-foreground">Your context powers personalized recommendations</p>
      </motion.div>

      {/* Profile overview */}
      <Card className="bg-card border-border shadow-card">
        <CardContent className="p-6">
          <div className="flex items-center gap-4 mb-6">
            <div className="flex h-16 w-16 items-center justify-center rounded-2xl gradient-primary text-2xl font-bold text-primary-foreground">
              {profile.avatar}
            </div>
            <div>
              <h2 className="text-xl font-bold">{profile.name}</h2>
              <p className="text-muted-foreground">{profile.role} · {profile.yearsExperience} years experience</p>
            </div>
          </div>

          <div className="grid sm:grid-cols-2 gap-6">
            <div className="space-y-4">
              <div>
                <label className="text-xs text-muted-foreground uppercase tracking-wider flex items-center gap-1"><Target className="h-3 w-3" /> Target Topic</label>
                <p className="text-sm font-medium mt-1">{profile.targetTopic}</p>
              </div>
              <div>
                <label className="text-xs text-muted-foreground uppercase tracking-wider flex items-center gap-1"><Gauge className="h-3 w-3" /> Current Level</label>
                <p className="text-sm font-medium mt-1 capitalize">{profile.proficiencyLevel}</p>
              </div>
              <div>
                <label className="text-xs text-muted-foreground uppercase tracking-wider flex items-center gap-1"><Briefcase className="h-3 w-3" /> Background</label>
                <p className="text-sm text-muted-foreground mt-1">{profile.background}</p>
              </div>
              <div>
                <label className="text-xs text-muted-foreground uppercase tracking-wider">Desired Outcome</label>
                <p className="text-sm text-muted-foreground mt-1">{profile.desiredOutcome}</p>
              </div>
            </div>
            <div className="space-y-4">
              <div>
                <label className="text-xs text-muted-foreground uppercase tracking-wider flex items-center gap-1"><Clock className="h-3 w-3" /> Weekly Time</label>
                <p className="text-sm font-medium mt-1">{profile.weeklyHours} hours/week</p>
              </div>
              <div>
                <label className="text-xs text-muted-foreground uppercase tracking-wider flex items-center gap-1"><Calendar className="h-3 w-3" /> Deadline</label>
                <p className="text-sm font-medium mt-1">{profile.deadline || 'No deadline set'}</p>
              </div>
              <div>
                <label className="text-xs text-muted-foreground uppercase tracking-wider">Urgency</label>
                <Badge variant="outline" className="mt-1 capitalize">{profile.urgency}</Badge>
              </div>
              <div>
                <label className="text-xs text-muted-foreground uppercase tracking-wider flex items-center gap-1"><BookOpen className="h-3 w-3" /> Preferred Formats</label>
                <div className="flex flex-wrap gap-1 mt-1">
                  {profile.preferredFormats.map(f => (
                    <Badge key={f} variant="secondary" className="text-xs capitalize">{f}</Badge>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Subtopic confidence */}
      <Card className="bg-card border-border shadow-card">
        <CardHeader className="pb-2">
          <CardTitle className="text-sm font-medium">Confidence by Subtopic</CardTitle>
        </CardHeader>
        <CardContent className="space-y-3">
          {profile.subtopicConfidence.map(sub => (
            <div key={sub.name}>
              <div className="flex justify-between text-sm mb-1">
                <span>{sub.name}</span>
                <span className="font-medium">{sub.confidence}%</span>
              </div>
              <Progress value={sub.confidence} className="h-2" />
            </div>
          ))}
        </CardContent>
      </Card>

      {/* Learning history */}
      <Card className="bg-card border-border shadow-card">
        <CardHeader className="pb-2">
          <CardTitle className="text-sm font-medium">Learning History</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-3">
            {history.map((h, i) => (
              <div key={i} className="flex items-center justify-between py-2 border-b border-border last:border-0">
                <div>
                  <p className="text-sm font-medium">{h.topic}</p>
                  <p className="text-xs text-muted-foreground">
                    {h.date} · {h.timeSpentMinutes}min · {h.engagementLevel} engagement
                    {h.skipped && ' · Skipped'}
                  </p>
                </div>
                <div className="text-right">
                  {h.score !== undefined && (
                    <p className={`text-sm font-medium ${h.score >= 70 ? 'text-success' : h.score >= 50 ? 'text-warning' : 'text-destructive'}`}>
                      {h.score}%
                    </p>
                  )}
                  <Badge variant={h.completed ? 'default' : 'outline'} className="text-xs">
                    {h.completed ? 'Completed' : 'In Progress'}
                  </Badge>
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
