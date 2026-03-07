import { useLearner } from '@/context/LearnerContext';
import { motion } from 'framer-motion';
import { useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Progress } from '@/components/ui/progress';
import { Dialog, DialogContent, DialogHeader, DialogTitle } from '@/components/ui/dialog';
import { ConceptNode } from '@/types/learner';

const statusColors: Record<string, string> = {
  mastered: 'bg-success border-success/50',
  learning: 'bg-info border-info/50',
  weak: 'bg-warning border-warning/50',
  'not-started': 'bg-muted border-border',
  recommended: 'bg-primary border-primary/50',
};

const statusLabels: Record<string, string> = {
  mastered: 'Mastered',
  learning: 'Learning',
  weak: 'Weak',
  'not-started': 'Not Started',
  recommended: 'Recommended',
};

export default function LearningMap() {
  const { currentLearner } = useLearner();
  const { concepts } = currentLearner;
  const [selected, setSelected] = useState<ConceptNode | null>(null);

  return (
    <div className="p-6 max-w-7xl mx-auto space-y-6">
      <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }}>
        <h1 className="text-2xl font-bold mb-1">Learning Map</h1>
        <p className="text-muted-foreground">Your knowledge graph for {currentLearner.profile.targetTopic}</p>
      </motion.div>

      {/* Legend */}
      <div className="flex flex-wrap gap-3">
        {Object.entries(statusLabels).map(([key, label]) => (
          <div key={key} className="flex items-center gap-2 text-xs">
            <div className={`h-3 w-3 rounded-full ${statusColors[key]}`} />
            <span className="text-muted-foreground">{label}</span>
          </div>
        ))}
      </div>

      {/* Visual map using SVG */}
      <Card className="bg-card border-border shadow-card overflow-hidden">
        <CardContent className="p-0">
          <div className="relative w-full overflow-x-auto" style={{ minHeight: 450 }}>
            <svg width="850" height="450" className="w-full" viewBox="0 0 850 450">
              {/* Draw edges */}
              {concepts.map(node =>
                node.dependencies.map(depId => {
                  const dep = concepts.find(c => c.id === depId);
                  if (!dep || !node.x || !node.y || !dep.x || !dep.y) return null;
                  return (
                    <line
                      key={`${depId}-${node.id}`}
                      x1={dep.x + 50}
                      y1={dep.y + 20}
                      x2={node.x + 50}
                      y2={node.y + 20}
                      stroke="hsl(var(--border))"
                      strokeWidth="2"
                      strokeDasharray="6 3"
                    />
                  );
                })
              )}
            </svg>

            {/* Draw nodes as positioned divs */}
            {concepts.map((node, i) => (
              <motion.button
                key={node.id}
                className={`absolute rounded-xl border-2 px-4 py-2 min-w-[110px] text-center cursor-pointer transition-all hover:scale-105 ${statusColors[node.status]}`}
                style={{ left: node.x, top: node.y }}
                initial={{ opacity: 0, scale: 0.8 }}
                animate={{ opacity: 1, scale: 1 }}
                transition={{ delay: i * 0.05 }}
                onClick={() => setSelected(node)}
              >
                <p className="text-xs font-semibold text-foreground truncate">{node.name}</p>
                <p className="text-[10px] text-muted-foreground">{node.mastery}%</p>
              </motion.button>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Concept grid */}
      <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
        {concepts.map((node, i) => (
          <motion.div
            key={node.id}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: i * 0.04 }}
          >
            <Card
              className="bg-card border-border shadow-card cursor-pointer hover:border-primary/30 transition-colors"
              onClick={() => setSelected(node)}
            >
              <CardContent className="p-4">
                <div className="flex items-center justify-between mb-2">
                  <h3 className="font-semibold text-sm">{node.name}</h3>
                  <span className={`text-[10px] px-2 py-0.5 rounded-full border ${statusColors[node.status]}`}>
                    {statusLabels[node.status]}
                  </span>
                </div>
                <Progress value={node.mastery} className="h-1.5 mb-2" />
                <p className="text-xs text-muted-foreground line-clamp-2">{node.description}</p>
              </CardContent>
            </Card>
          </motion.div>
        ))}
      </div>

      {/* Detail dialog */}
      <Dialog open={!!selected} onOpenChange={() => setSelected(null)}>
        <DialogContent className="bg-card border-border">
          {selected && (
            <>
              <DialogHeader>
                <DialogTitle className="flex items-center gap-2">
                  {selected.name}
                  <span className={`text-[10px] px-2 py-0.5 rounded-full border ${statusColors[selected.status]}`}>
                    {statusLabels[selected.status]}
                  </span>
                </DialogTitle>
              </DialogHeader>
              <div className="space-y-4">
                <div>
                  <p className="text-sm text-muted-foreground mb-2">{selected.description}</p>
                  <Progress value={selected.mastery} className="h-2" />
                  <p className="text-xs text-muted-foreground mt-1">Mastery: {selected.mastery}%</p>
                </div>
                <div>
                  <h4 className="text-sm font-semibold mb-1">Why it Matters</h4>
                  <p className="text-sm text-muted-foreground">{selected.whyItMatters}</p>
                </div>
                <div>
                  <h4 className="text-sm font-semibold mb-1">Recommended Action</h4>
                  <p className="text-sm text-primary">{selected.recommendedAction}</p>
                </div>
                {selected.dependencies.length > 0 && (
                  <div>
                    <h4 className="text-sm font-semibold mb-1">Prerequisites</h4>
                    <div className="flex flex-wrap gap-1">
                      {selected.dependencies.map(depId => {
                        const dep = concepts.find(c => c.id === depId);
                        return dep ? (
                          <Badge key={depId} variant="secondary" className="text-xs">{dep.name}</Badge>
                        ) : null;
                      })}
                    </div>
                  </div>
                )}
                <div>
                  <h4 className="text-sm font-semibold mb-1">Unlocks</h4>
                  <div className="flex flex-wrap gap-1">
                    {concepts.filter(c => c.dependencies.includes(selected.id)).map(c => (
                      <Badge key={c.id} variant="outline" className="text-xs">{c.name}</Badge>
                    ))}
                    {concepts.filter(c => c.dependencies.includes(selected.id)).length === 0 && (
                      <span className="text-xs text-muted-foreground">Advanced — no further unlocks mapped</span>
                    )}
                  </div>
                </div>
              </div>
            </>
          )}
        </DialogContent>
      </Dialog>
    </div>
  );
}
