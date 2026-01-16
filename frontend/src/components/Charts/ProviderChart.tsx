import { PieChart, Pie, Cell, ResponsiveContainer, Legend, Tooltip } from 'recharts';

interface ProviderChartProps {
    data: Array<{ name: string; value: number; color: string }>;
}

const COLORS = {
    'Vodafone': '#e60000',
    'Telefónica': '#019df4',
    'Acens': '#00a651',
    'default': '#8b5cf6'
};

export function ProviderChart({ data }: ProviderChartProps) {
    const CustomTooltip = ({ active, payload }: any) => {
        if (active && payload && payload.length) {
            return (
                <div className="bg-slate-900/95 backdrop-blur-sm border border-white/10 rounded-xl p-4 shadow-2xl">
                    <p className="text-white font-bold text-sm">{payload[0].name}</p>
                    <p className="text-emerald-400 font-black text-lg mt-1">
                        ${payload[0].value.toLocaleString()}
                    </p>
                    <p className="text-slate-400 text-xs mt-1">
                        {((payload[0].value / data.reduce((sum, item) => sum + item.value, 0)) * 100).toFixed(1)}% del total
                    </p>
                </div>
            );
        }
        return null;
    };

    const CustomLabel = ({ cx, cy, midAngle, innerRadius, outerRadius, percent }: any) => {
        const RADIAN = Math.PI / 180;
        const radius = innerRadius + (outerRadius - innerRadius) * 0.5;
        const x = cx + radius * Math.cos(-midAngle * RADIAN);
        const y = cy + radius * Math.sin(-midAngle * RADIAN);

        if (percent < 0.05) return null; // Don't show label if less than 5%

        return (
            <text
                x={x}
                y={y}
                fill="white"
                textAnchor={x > cx ? 'start' : 'end'}
                dominantBaseline="central"
                className="font-black text-sm"
            >
                {`${(percent * 100).toFixed(0)}%`}
            </text>
        );
    };

    return (
        <ResponsiveContainer width="100%" height="100%">
            <PieChart>
                <Pie
                    data={data}
                    cx="50%"
                    cy="50%"
                    labelLine={false}
                    label={CustomLabel}
                    outerRadius={120}
                    innerRadius={70}
                    fill="#8884d8"
                    dataKey="value"
                    paddingAngle={2}
                >
                    {data.map((entry, index) => (
                        <Cell
                            key={`cell-${index}`}
                            fill={entry.color || COLORS.default}
                            className="hover:opacity-80 transition-opacity cursor-pointer"
                        />
                    ))}
                </Pie>
                <Tooltip content={<CustomTooltip />} />
                <Legend
                    verticalAlign="bottom"
                    height={36}
                    formatter={(value, entry: any) => {
                        const displayValue = entry?.payload?.value ?? 0;
                        return (
                            <span className="text-slate-300 font-semibold text-sm">
                                {value} - ${Number(displayValue).toLocaleString()}
                            </span>
                        );
                    }}
                />
            </PieChart>
        </ResponsiveContainer>
    );
}
