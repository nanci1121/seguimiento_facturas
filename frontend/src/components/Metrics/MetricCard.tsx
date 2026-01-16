import React from 'react';
import type { LucideIcon } from 'lucide-react';
import { TrendingUp, TrendingDown } from 'lucide-react';

interface MetricCardProps {
    title: string;
    value: string | number;
    icon: LucideIcon;
    trend?: string;
    isPositive?: boolean;
    type?: 'income' | 'expense' | 'neutral';
}

const typeStyles = {
    income: 'from-emerald-600/20 to-emerald-900/10 text-emerald-400 border-emerald-500/20 glow-emerald',
    expense: 'from-rose-600/20 to-rose-900/10 text-rose-400 border-rose-500/20 glow-rose',
    neutral: 'from-violet-600/20 to-violet-900/10 text-violet-400 border-violet-500/20 glow-violet',
};

export const MetricCard: React.FC<MetricCardProps> = ({ title, value, icon: Icon, trend, isPositive, type = 'neutral' }) => {
    const styles = typeStyles[type];

    return (
        <div className={`glass-panel p-6 bg-gradient-to-br transition-all hover:scale-[1.02] duration-300 ${styles} animate-fade-in`}>
            <div className="flex justify-between items-start mb-6">
                <div className="p-3 rounded-2xl bg-white/5 border border-white/10">
                    <Icon size={24} />
                </div>
                {trend && (
                    <div className={`flex items-center gap-1 text-[10px] font-black uppercase tracking-widest px-2.5 py-1 rounded-full bg-white/5 border border-white/10 ${isPositive ? 'text-emerald-400' : 'text-rose-400'}`}>
                        {isPositive ? <TrendingUp size={10} /> : <TrendingDown size={10} />}
                        {trend}
                    </div>
                )}
            </div>
            <div>
                <p className="text-xs font-bold uppercase tracking-[0.1em] text-slate-400 mb-2">{title}</p>
                <h3 className="text-3xl font-black tracking-tight text-white mb-1">{value}</h3>
                <div className="w-full h-1 bg-white/5 rounded-full overflow-hidden mt-3">
                    <div className={`h-full rounded-full ${type === 'income' ? 'bg-emerald-500' : type === 'expense' ? 'bg-rose-500' : 'bg-violet-500'}`} style={{ width: '65%' }}></div>
                </div>
            </div>
        </div>
    );
};
