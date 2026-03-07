import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Sparkles, ArrowRight, Brain, Target, Zap, BookOpen } from 'lucide-react';
import { Button } from '@/components/ui/button';

export default function Landing() {
  const navigate = useNavigate();

  return (
    <div className="min-h-screen bg-background flex flex-col">
      {/* Nav */}
      <nav className="flex items-center justify-between px-6 py-4 border-b border-border/50">
        <div className="flex items-center gap-2">
          <div className="flex h-8 w-8 items-center justify-center rounded-lg gradient-primary">
            <Sparkles className="h-4 w-4 text-primary-foreground" />
          </div>
          <span className="text-xl font-bold">NextLearn</span>
        </div>
        <Button variant="outline" size="sm" onClick={() => navigate('/dashboard')}>
          Launch App <ArrowRight className="ml-1 h-4 w-4" />
        </Button>
      </nav>

      {/* Hero */}
      <div className="flex-1 flex items-center justify-center px-6">
        <div className="max-w-3xl text-center">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
          >
            <div className="inline-flex items-center gap-2 rounded-full bg-primary/10 px-4 py-1.5 text-sm text-primary mb-8">
              <Sparkles className="h-3.5 w-3.5" />
              AI-Powered Learning Coach
            </div>
            <h1 className="text-5xl md:text-6xl font-extrabold tracking-tight mb-6">
              Know exactly{' '}
              <span className="text-gradient-primary">what to learn next</span>
            </h1>
            <p className="text-xl text-muted-foreground mb-10 max-w-2xl mx-auto leading-relaxed">
              NextLearn analyzes your skills, goals, and learning patterns to recommend
              the highest-impact next step. Stop guessing, start growing.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Button size="lg" className="gradient-primary text-primary-foreground font-semibold px-8 shadow-glow" onClick={() => navigate('/dashboard')}>
                Try the Demo <ArrowRight className="ml-2 h-4 w-4" />
              </Button>
              <Button size="lg" variant="outline" onClick={() => navigate('/dashboard')}>
                View Sample Learners
              </Button>
            </div>
          </motion.div>

          {/* Feature cards */}
          <motion.div
            className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mt-20"
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3, duration: 0.6 }}
          >
            {[
              { icon: Brain, title: 'Smart Recommendations', desc: 'Personalized learning paths based on your data' },
              { icon: Target, title: 'Gap Analysis', desc: 'Identifies weak spots before they slow you down' },
              { icon: Zap, title: 'Practice Scenarios', desc: 'Real-world exercises matched to your level' },
              { icon: BookOpen, title: 'Curated Resources', desc: 'Exact video snippets & articles that matter' },
            ].map((f, i) => (
              <div key={i} className="rounded-xl border border-border bg-card p-5 text-left shadow-card hover:border-primary/30 transition-colors">
                <f.icon className="h-8 w-8 text-primary mb-3" />
                <h3 className="font-semibold mb-1">{f.title}</h3>
                <p className="text-sm text-muted-foreground">{f.desc}</p>
              </div>
            ))}
          </motion.div>
        </div>
      </div>

      {/* Footer */}
      <footer className="py-6 text-center text-sm text-muted-foreground border-t border-border/50">
        NextLearn — Demo Prototype
      </footer>
    </div>
  );
}
