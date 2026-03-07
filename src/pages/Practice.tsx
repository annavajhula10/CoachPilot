import { useLearner } from '@/context/LearnerContext';
import { motion } from 'framer-motion';
import { Card, CardContent } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Clock, Dumbbell, CheckSquare } from 'lucide-react';

const difficultyColor: Record<string, string> = {
  beginner: 'bg-success/20 text-success',
  intermediate: 'bg-warning/20 text-warning',
  advanced: 'bg-destructive/20 text-destructive',
  expert: 'bg-accent/20 text-accent',
};

export default function Practice() {
  const { currentLearner } = useLearner();
  const { scenarios } = currentLearner;

  return (
    <div className="p-6 max-w-5xl mx-auto space-y-6">
      <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }}>
        <h1 className="text-2xl font-bold mb-1 flex items-center gap-2">
          <Dumbbell className="h-6 w-6 text-primary" />
          Practice Scenarios
        </h1>
        <p className="text-muted-foreground">Real-world exercises matched to your level and profession</p>
      </motion.div>

      <div className="space-y-4">
        {scenarios.map((scenario, i) => (
          <motion.div key={scenario.id} initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.08 }}>
            <Card className="bg-card border-border shadow-card hover:border-primary/20 transition-colors">
              <CardContent className="p-6">
                <div className="flex flex-wrap items-center gap-2 mb-3">
                  <h3 className="font-semibold text-lg">{scenario.title}</h3>
                  <span className={`text-xs px-2 py-0.5 rounded-full ${difficultyColor[scenario.difficulty]}`}>
                    {scenario.difficulty}
                  </span>
                  <span className="text-xs text-muted-foreground flex items-center gap-1">
                    <Clock className="h-3 w-3" />{scenario.estimatedMinutes} min
                  </span>
                </div>

                <p className="text-sm text-muted-foreground mb-4 leading-relaxed">{scenario.description}</p>

                <div className="flex flex-wrap gap-1.5 mb-4">
                  {scenario.skillsTested.map(skill => (
                    <Badge key={skill} variant="secondary" className="text-xs">{skill}</Badge>
                  ))}
                </div>

                <div className="border-t border-border pt-3">
                  <h4 className="text-xs font-semibold uppercase tracking-wider text-muted-foreground mb-2 flex items-center gap-1">
                    <CheckSquare className="h-3 w-3" /> Evaluation Rubric
                  </h4>
                  <ul className="grid sm:grid-cols-2 gap-1">
                    {scenario.rubric.map((item, j) => (
                      <li key={j} className="text-xs text-muted-foreground flex items-center gap-1.5">
                        <div className="h-1 w-1 rounded-full bg-primary flex-shrink-0" />
                        {item}
                      </li>
                    ))}
                  </ul>
                </div>
              </CardContent>
            </Card>
          </motion.div>
        ))}
      </div>
    </div>
  );
}
