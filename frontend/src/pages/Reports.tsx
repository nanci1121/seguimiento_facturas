import { useState, useEffect } from 'react';
import { BarChart3, TrendingUp, Calendar, Download, Filter, FileSpreadsheet } from 'lucide-react';
import { invoiceService } from '../services/api';

export function Reports() {
    const [invoices, setInvoices] = useState<any[]>([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        loadInvoices();
    }, []);

    const loadInvoices = async () => {
        try {
            const response = await invoiceService.getAll();
            setInvoices(response.data);
        } catch (error) {
            console.error('Error loading invoices:', error);
        } finally {
            setLoading(false);
        }
    };

    // Calculate monthly totals
    const monthlyData = invoices.reduce((acc, inv) => {
        if (!inv.date_issued) return acc;
        const date = new Date(inv.date_issued);
        const monthKey = `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}`;
        acc[monthKey] = (acc[monthKey] || 0) + (inv.total_amount || 0);
        return acc;
    }, {} as Record<string, number>);

    const sortedMonths = Object.entries(monthlyData).sort(([a], [b]) => a.localeCompare(b));

    return (
        <div className="space-y-8">
            {/* Header */}
            <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-6">
                <div>
                    <h2 className="text-4xl font-black text-white tracking-tighter flex items-center gap-4">
                        <div className="p-3 bg-gradient-to-br from-violet-600 to-cyan-500 rounded-2xl">
                            <BarChart3 size={32} />
                        </div>
                        Reportes y Análisis
                    </h2>
                    <p className="text-slate-400 font-medium mt-2">Análisis detallado de gastos y tendencias</p>
                </div>
                <div className="flex gap-4">
                    <button className="bg-white/5 hover:bg-white/10 text-slate-300 font-bold py-3 px-6 rounded-2xl text-sm transition-all flex items-center gap-2">
                        <Filter size={18} />
                        Filtrar
                    </button>
                    <button className="bg-violet-600 hover:bg-violet-500 text-white px-8 py-3 rounded-2xl font-black flex items-center gap-3 transition-all shadow-2xl shadow-violet-600/30 active:scale-95">
                        <Download size={20} />
                        EXPORTAR
                    </button>
                </div>
            </div>

            {/* Summary Cards */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
                <div className="glass-panel p-6 hover:scale-105 transition-transform">
                    <div className="flex items-center justify-between mb-4">
                        <div className="p-3 bg-violet-600/20 rounded-xl">
                            <FileSpreadsheet className="text-violet-400" size={24} />
                        </div>
                        <span className="text-xs font-black uppercase tracking-wider text-slate-500">Total</span>
                    </div>
                    <p className="text-3xl font-black text-white">{invoices.length}</p>
                    <p className="text-sm text-slate-400 font-semibold mt-1">Facturas procesadas</p>
                </div>

                <div className="glass-panel p-6 hover:scale-105 transition-transform">
                    <div className="flex items-center justify-between mb-4">
                        <div className="p-3 bg-cyan-600/20 rounded-xl">
                            <TrendingUp className="text-cyan-400" size={24} />
                        </div>
                        <span className="text-xs font-black uppercase tracking-wider text-slate-500">Promedio</span>
                    </div>
                    <p className="text-3xl font-black text-white">
                        ${invoices.length > 0 ? Math.round(invoices.reduce((sum, inv) => sum + (inv.total_amount || 0), 0) / invoices.length).toLocaleString() : 0}
                    </p>
                    <p className="text-sm text-slate-400 font-semibold mt-1">Por factura</p>
                </div>

                <div className="glass-panel p-6 hover:scale-105 transition-transform">
                    <div className="flex items-center justify-between mb-4">
                        <div className="p-3 bg-emerald-600/20 rounded-xl">
                            <Calendar className="text-emerald-400" size={24} />
                        </div>
                        <span className="text-xs font-black uppercase tracking-wider text-slate-500">Meses</span>
                    </div>
                    <p className="text-3xl font-black text-white">{Object.keys(monthlyData).length}</p>
                    <p className="text-sm text-slate-400 font-semibold mt-1">Con actividad</p>
                </div>

                <div className="glass-panel p-6 hover:scale-105 transition-transform">
                    <div className="flex items-center justify-between mb-4">
                        <div className="p-3 bg-rose-600/20 rounded-xl">
                            <BarChart3 className="text-rose-400" size={24} />
                        </div>
                        <span className="text-xs font-black uppercase tracking-wider text-slate-500">Mayor</span>
                    </div>
                    <p className="text-3xl font-black text-white">
                        ${Math.max(...invoices.map(inv => inv.total_amount || 0), 0).toLocaleString()}
                    </p>
                    <p className="text-sm text-slate-400 font-semibold mt-1">Factura más alta</p>
                </div>
            </div>

            {/* Monthly Trend Chart */}
            <div className="glass-panel p-10">
                <div className="mb-8">
                    <h3 className="text-2xl font-black text-white">Tendencia Mensual</h3>
                    <p className="text-xs text-slate-500 font-bold uppercase tracking-widest mt-1">Gastos acumulados por mes</p>
                </div>

                {loading ? (
                    <div className="flex items-center justify-center py-20">
                        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-violet-500"></div>
                    </div>
                ) : sortedMonths.length > 0 ? (
                    <div className="space-y-4">
                        {sortedMonths.map(([month, total], index) => {
                            const maxTotal = Math.max(...Object.values(monthlyData));
                            const percentage = (total / maxTotal) * 100;
                            const date = new Date(month + '-01');
                            const monthName = date.toLocaleDateString('es-ES', { month: 'long', year: 'numeric' });

                            return (
                                <div key={month} className="animate-fade-in" style={{ animationDelay: `${index * 50}ms` }}>
                                    <div className="flex items-center justify-between mb-2">
                                        <span className="text-sm font-bold text-white capitalize">{monthName}</span>
                                        <span className="text-lg font-black text-violet-400">${total.toLocaleString()}</span>
                                    </div>
                                    <div className="h-3 bg-white/5 rounded-full overflow-hidden">
                                        <div
                                            className="h-full bg-gradient-to-r from-violet-600 to-cyan-500 rounded-full transition-all duration-1000 ease-out"
                                            style={{ width: `${percentage}%` }}
                                        />
                                    </div>
                                </div>
                            );
                        })}
                    </div>
                ) : (
                    <div className="text-center py-20 opacity-40">
                        <BarChart3 size={60} className="mx-auto mb-4" />
                        <p className="text-lg font-black uppercase tracking-widest text-slate-500">Sin datos para mostrar</p>
                    </div>
                )}
            </div>

            {/* Provider Breakdown */}
            <div className="glass-panel p-10">
                <div className="mb-8">
                    <h3 className="text-2xl font-black text-white">Desglose por Proveedor</h3>
                    <p className="text-xs text-slate-500 font-bold uppercase tracking-widest mt-1">Análisis detallado de gastos</p>
                </div>

                <div className="overflow-x-auto">
                    <table className="w-full text-left border-collapse">
                        <thead>
                            <tr className="text-slate-500 text-[11px] font-black uppercase tracking-[0.3em] border-b border-white/10">
                                <th className="px-6 py-4">Proveedor</th>
                                <th className="px-6 py-4 text-right">Facturas</th>
                                <th className="px-6 py-4 text-right">Total</th>
                                <th className="px-6 py-4 text-right">Promedio</th>
                                <th className="px-6 py-4 text-right">% del Total</th>
                            </tr>
                        </thead>
                        <tbody className="divide-y divide-white/5">
                            {(() => {
                                const providerStats = invoices.reduce((acc, inv) => {
                                    const provider = inv.issuer_name || 'Desconocido';
                                    if (!acc[provider]) {
                                        acc[provider] = { count: 0, total: 0 };
                                    }
                                    acc[provider].count++;
                                    acc[provider].total += inv.total_amount || 0;
                                    return acc;
                                }, {} as Record<string, { count: number; total: number }>);

                                const totalAmount = Object.values(providerStats).reduce((sum, stat) => sum + stat.total, 0);

                                return Object.entries(providerStats)
                                    .sort(([, a], [, b]) => b.total - a.total)
                                    .map(([provider, stats], index) => {
                                        const percentage = totalAmount > 0 ? (stats.total / totalAmount * 100) : 0;
                                        const average = stats.total / stats.count;

                                        return (
                                            <tr key={provider} className="hover:bg-white/5 transition-all group animate-fade-in" style={{ animationDelay: `${index * 50}ms` }}>
                                                <td className="px-6 py-5">
                                                    <div className="flex items-center gap-3">
                                                        <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-violet-600/20 to-cyan-600/20 flex items-center justify-center font-black text-sm border border-white/10">
                                                            {provider.substring(0, 2).toUpperCase()}
                                                        </div>
                                                        <span className="font-bold text-white">{provider}</span>
                                                    </div>
                                                </td>
                                                <td className="px-6 py-5 text-right font-semibold text-slate-300">{stats.count}</td>
                                                <td className="px-6 py-5 text-right font-black text-white text-lg">${stats.total.toLocaleString()}</td>
                                                <td className="px-6 py-5 text-right font-semibold text-slate-400">${Math.round(average).toLocaleString()}</td>
                                                <td className="px-6 py-5 text-right">
                                                    <div className="flex items-center justify-end gap-3">
                                                        <div className="w-20 h-2 bg-white/10 rounded-full overflow-hidden">
                                                            <div
                                                                className="h-full bg-gradient-to-r from-violet-600 to-cyan-500 rounded-full"
                                                                style={{ width: `${percentage}%` }}
                                                            />
                                                        </div>
                                                        <span className="font-black text-violet-400 text-sm w-12">{percentage.toFixed(1)}%</span>
                                                    </div>
                                                </td>
                                            </tr>
                                        );
                                    });
                            })()}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    );
}
