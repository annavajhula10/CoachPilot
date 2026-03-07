import { useLearner } from '@/context/LearnerContext';
import { motion } from 'framer-motion';
import { Card, CardContent } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { BookOpen, ExternalLink, Play, FileText, BookMarked, GraduationCap, Video, Clock } from 'lucide-react';

const typeIcons: Record<string, typeof BookOpen> = {
  article: FileText,
  documentation: BookOpen,
  tutorial: GraduationCap,
  book: BookMarked,
  course: GraduationCap,
  video: Video,
};

const typeColors: Record<string, string> = {
  article: 'bg-info/20 text-info',
  documentation: 'bg-muted text-muted-foreground',
  tutorial: 'bg-success/20 text-success',
  book: 'bg-accent/20 text-accent',
  course: 'bg-primary/20 text-primary',
  video: 'bg-warning/20 text-warning',
};

export default function Resources() {
  const { currentLearner } = useLearner();
  const { resources } = currentLearner;

  return (
    <div className="p-6 max-w-5xl mx-auto space-y-6">
      <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }}>
        <h1 className="text-2xl font-bold mb-1 flex items-center gap-2">
          <BookOpen className="h-6 w-6 text-primary" />
          Recommended Resources
        </h1>
        <p className="text-muted-foreground">Curated external content with specific snippets highlighted</p>
      </motion.div>

      <div className="space-y-4">
        {resources.map((res, i) => {
          const TypeIcon = typeIcons[res.type] || BookOpen;
          return (
            <motion.div key={res.id} initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.06 }}>
              <Card className="bg-card border-border shadow-card hover:border-primary/20 transition-colors">
                <CardContent className="p-5">
                  <div className="flex items-start gap-4">
                    <div className={`flex items-center justify-center h-10 w-10 rounded-lg flex-shrink-0 ${typeColors[res.type]}`}>
                      <TypeIcon className="h-5 w-5" />
                    </div>
                    <div className="flex-1 min-w-0">
                      <div className="flex items-center gap-2 mb-1">
                        <h3 className="font-semibold">{res.title}</h3>
                        <ExternalLink className="h-3.5 w-3.5 text-muted-foreground flex-shrink-0" />
                      </div>
                      <p className="text-xs text-muted-foreground mb-2">by {res.creator}</p>
                      <p className="text-sm text-muted-foreground mb-3">{res.reason}</p>

                      {res.snippet && (
                        <div className="rounded-lg bg-secondary/50 border border-border p-3">
                          <div className="flex items-center gap-2 mb-1">
                            <Play className="h-3.5 w-3.5 text-primary" />
                            <span className="text-xs font-semibold text-primary">Relevant Snippet</span>
                            <span className="text-xs text-muted-foreground flex items-center gap-1">
                              <Clock className="h-3 w-3" />
                              {res.snippet.timestampStart} — {res.snippet.timestampEnd}
                            </span>
                          </div>
                          <p className="text-xs text-muted-foreground">{res.snippet.description}</p>
                        </div>
                      )}
                    </div>
                    <Badge variant="outline" className="text-xs flex-shrink-0 capitalize">{res.type}</Badge>
                  </div>
                </CardContent>
              </Card>
            </motion.div>
          );
        })}
      </div>
    </div>
  );
}
