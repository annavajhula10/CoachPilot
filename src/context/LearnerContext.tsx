import { createContext, useContext, useState, ReactNode } from 'react';
import { LearnerData } from '@/types/learner';
import { sampleLearners } from '@/data/sampleData';

interface LearnerContextType {
  currentLearner: LearnerData;
  setCurrentLearnerIndex: (index: number) => void;
  currentIndex: number;
  allLearners: LearnerData[];
  toggleRecommendationComplete: (id: string) => void;
}

const LearnerContext = createContext<LearnerContextType | null>(null);

export function LearnerProvider({ children }: { children: ReactNode }) {
  const [currentIndex, setCurrentIndex] = useState(0);
  const [learners, setLearners] = useState<LearnerData[]>(sampleLearners);

  const toggleRecommendationComplete = (id: string) => {
    setLearners(prev => prev.map((l, i) =>
      i === currentIndex
        ? { ...l, recommendations: l.recommendations.map(r => r.id === id ? { ...r, completed: !r.completed } : r) }
        : l
    ));
  };

  return (
    <LearnerContext.Provider value={{
      currentLearner: learners[currentIndex],
      setCurrentLearnerIndex: setCurrentIndex,
      currentIndex,
      allLearners: learners,
      toggleRecommendationComplete,
    }}>
      {children}
    </LearnerContext.Provider>
  );
}

export const useLearner = () => {
  const ctx = useContext(LearnerContext);
  if (!ctx) throw new Error('useLearner must be used within LearnerProvider');
  return ctx;
};
