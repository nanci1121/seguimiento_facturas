import { useEffect, useState } from 'react';
import { LayoutDashboard, FileText, Upload, Users, TrendingUp, Search, Bell, Settings, PieChart, Wallet, ShoppingCart } from 'lucide-react';
import { MetricCard } from './components/Metrics/MetricCard';
import { ProviderChart } from './components/Charts/ProviderChart';
import { ThemeToggle } from './components/ThemeToggle';
import { invoiceService } from './services/api';
import './styles/main.css';

function App() {
  const [metrics, setMetrics] = useState<any>(null);
  const [invoices, setInvoices] = useState<any[]>([]);
  const [uploading, setUploading] = useState(false);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      const [mRes, iRes] = await Promise.all([
        invoiceService.getMetrics(),
        invoiceService.getAll()
      ]);
      setMetrics(mRes.data);
      setInvoices(iRes.data);
    } catch (err) {
      console.error("Error loading dashboard data", err);
    }
  };

  const handleFileUpload = async (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (!file) return;

    setUploading(true);
    try {
      await invoiceService.upload(file);
      // Reload data after successful upload
      await loadData();
      alert('✅ Factura procesada correctamente');
    } catch (error) {
      console.error('Error uploading invoice:', error);
      alert('❌ Error al procesar la factura');
    } finally {
      setUploading(false);
      // Reset input
      event.target.value = '';
    }
  };

  return (
    <div className="flex h-screen text-slate-200">
      {/* Sidebar */}
      <aside className="w-20 lg:w-72 glass-panel m-4 mr-0 flex flex-col overflow-hidden border-white/5 relative z-20 transition-all">
        <div className="p-8">
          <h1 className="text-2xl font-black flex items-center gap-3">
            <div className="p-2 bg-violet-600 rounded-xl glow-violet active:scale-95 transition-transform">
              <FileText className="text-white" size={24} />
            </div>
            <span className="text-gradient hidden lg:inline">FactuDash</span>
          </h1>
        </div>

        <nav className="flex-1 px-4 lg:px-6 space-y-4 mt-4">
          <div className="hidden lg:block">
            <p className="text-[10px] font-black uppercase tracking-[0.3em] text-slate-500 mb-6 px-4">Centro de Control</p>
          </div>

          <a href="#" className="flex items-center justify-center lg:justify-start gap-4 px-4 py-4 bg-violet-600/10 border border-violet-500/20 rounded-2xl text-violet-400 group transition-all">
            <LayoutDashboard size={20} className="group-hover:scale-110 transition-transform" />
            <span className="font-bold hidden lg:inline pt-0.5">Visión General</span>
          </a>

          <a href="#" className="flex items-center justify-center lg:justify-start gap-4 px-4 py-4 text-slate-500 hover:text-white hover:bg-white/5 rounded-2xl transition-all group">
            <Wallet size={20} className="group-hover:translate-x-1 transition-transform" />
            <span className="font-semibold hidden lg:inline">Ingresos</span>
          </a>

          <a href="#" className="flex items-center justify-center lg:justify-start gap-4 px-4 py-4 text-slate-500 hover:text-white hover:bg-white/5 rounded-2xl transition-all group">
            <ShoppingCart size={20} className="group-hover:translate-x-1 transition-transform" />
            <span className="font-semibold hidden lg:inline">Gastos</span>
          </a>

          <div className="pt-8 hidden lg:block border-t border-white/5 mt-8">
            <p className="text-[10px] font-black uppercase tracking-[0.3em] text-slate-500 mb-6 px-4">Herramientas</p>
          </div>

          <a href="#" className="flex items-center justify-center lg:justify-start gap-4 px-4 py-4 text-slate-500 hover:text-white hover:bg-white/5 rounded-2xl transition-all group">
            <PieChart size={20} />
            <span className="font-semibold hidden lg:inline">Reportes</span>
          </a>

          <a href="#" className="flex items-center justify-center lg:justify-start gap-4 px-4 py-4 text-slate-500 hover:text-white hover:bg-white/5 rounded-2xl transition-all group">
            <Settings size={20} />
            <span className="font-semibold hidden lg:inline">Ajustes</span>
          </a>
        </nav>

        <div className="p-6 mt-auto border-t border-white/5 hidden lg:block">
          <div className="flex items-center gap-3 p-4 rounded-2xl bg-white/5 border border-white/5 hover:bg-white/10 transition-colors cursor-pointer group">
            <div className="w-10 h-10 rounded-full bg-gradient-to-tr from-violet-600 to-cyan-500 group-hover:scale-110 transition-transform" />
            <div className="overflow-hidden">
              <p className="text-sm font-black text-white truncate">Admin Principal</p>
              <p className="text-[10px] font-bold text-violet-400 uppercase tracking-wider">Plan Business</p>
            </div>
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1 overflow-y-auto p-4 lg:p-10 custom-scrollbar relative z-10 animate-fade-in">
        <header className="mb-12 flex flex-col md:flex-row justify-between items-start md:items-center gap-6 sticky top-0 bg-transparent backdrop-blur-md py-4 z-30">
          <div>
            <h2 className="text-4xl font-black text-white tracking-tighter">Dashboard de Facturas</h2>
            <p className="text-slate-400 font-medium mt-1">Control y gestión de facturas de proveedores.</p>
          </div>
          <div className="flex items-center gap-4 w-full md:w-auto">
            <div className="relative flex-1 md:flex-none">
              <Search className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-500" size={18} />
              <input
                type="text"
                placeholder="Buscar transacción..."
                className="bg-white/5 border border-white/10 rounded-2xl pl-12 pr-6 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-violet-500/20 transition-all w-full md:w-64"
              />
            </div>
            <ThemeToggle />
            <button className="hidden sm:flex p-3 rounded-2xl bg-white/5 border border-white/10 hover:bg-white/10 transition-all">
              <Bell size={20} />
            </button>
            <input
              type="file"
              id="invoice-upload"
              accept=".pdf,.xml"
              onChange={handleFileUpload}
              className="hidden"
            />
            <button
              onClick={() => document.getElementById('invoice-upload')?.click()}
              disabled={uploading}
              className="bg-violet-600 hover:bg-violet-500 disabled:bg-gray-600 disabled:cursor-not-allowed text-white px-8 py-3 rounded-2xl font-black flex items-center gap-3 transition-all shadow-2xl shadow-violet-600/30 active:scale-95 group"
            >
              <Upload size={20} className={uploading ? 'animate-bounce' : 'group-hover:-translate-y-1 transition-transform'} />
              <span>{uploading ? 'PROCESANDO...' : 'NUEVA FACTURA'}</span>
            </button>
          </div>
        </header>

        {/* Metrics Grid - Simplified for Invoice Tracking */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12">
          <MetricCard
            title="Total Facturado"
            value={`$${(metrics?.total_invoiced || 0).toLocaleString()}`}
            icon={FileText}
            trend={`${invoices.length} facturas`}
            isPositive={true}
            type="expense"
          />
          <MetricCard
            title="Facturas Este Mes"
            value={`$${(invoices.filter(inv => {
              if (!inv.date_issued) return false;
              const invDate = new Date(inv.date_issued);
              const now = new Date();
              return invDate.getMonth() === now.getMonth() && invDate.getFullYear() === now.getFullYear();
            }).reduce((sum, inv) => sum + (inv.total_amount || 0), 0)).toLocaleString()}`}
            icon={TrendingUp}
            trend={`${invoices.filter(inv => {
              if (!inv.date_issued) return false;
              const invDate = new Date(inv.date_issued);
              const now = new Date();
              return invDate.getMonth() === now.getMonth() && invDate.getFullYear() === now.getFullYear();
            }).length} facturas`}
            isPositive={false}
            type="neutral"
          />
          <MetricCard
            title="Proveedores Activos"
            value={new Set(invoices.map(inv => inv.issuer_name).filter(Boolean)).size.toString()}
            icon={Users}
            trend="Vodafone, Telefónica, Acens"
            type="neutral"
          />
        </div>

        {/* Dynamic Section: Provider Distribution Chart */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8 mb-12">
          <div className="lg:col-span-2 glass-panel p-10 relative overflow-hidden group min-h-[500px]">
            <div className="absolute top-0 right-0 p-8 opacity-10 group-hover:opacity-20 transition-opacity">
              <PieChart size={120} />
            </div>
            <div className="flex justify-between items-center mb-10 relative z-10">
              <div>
                <h3 className="text-xl font-black text-white">Distribución por Proveedor</h3>
                <p className="text-xs text-slate-500 font-bold uppercase tracking-widest mt-1">Gastos totales por empresa</p>
              </div>
            </div>
            <ProviderChart data={(() => {
              // Calculate total by provider
              const providerTotals: Record<string, number> = invoices.reduce((acc, inv) => {
                const provider = inv.issuer_name || 'Desconocido';
                acc[provider] = (acc[provider] || 0) + (Number(inv.total_amount) || 0);
                return acc;
              }, {} as Record<string, number>);

              // Map to chart data with colors
              const getProviderColor = (name: string) => {
                if (name.includes('Vodafone')) return '#e60000';
                if (name.includes('Telefónica') || name.includes('Movistar')) return '#019df4';
                if (name.includes('Acens') || name.includes('Soluciones')) return '#00a651';
                return '#8b5cf6';
              };

              return Object.entries(providerTotals).map(([name, value]) => ({
                name: name.length > 30 ? name.substring(0, 27) + '...' : name,
                value: value,
                color: getProviderColor(name)
              }));
            })()} />
          </div>

          <div className="glass-panel p-10">
            <h3 className="text-xl font-black text-white mb-8">Detalles por Proveedor</h3>
            <div className="space-y-8">
              {(() => {
                // Calculate total by provider (same logic as donut chart)
                const providerTotals: Record<string, number> = invoices.reduce((acc, inv) => {
                  const provider = inv.issuer_name || 'Desconocido';
                  acc[provider] = (acc[provider] || 0) + (Number(inv.total_amount) || 0);
                  return acc;
                }, {} as Record<string, number>);

                const getProviderColor = (name: string) => {
                  if (name.includes('Vodafone')) return '#e60000';
                  if (name.includes('Telefónica') || name.includes('Movistar')) return '#019df4';
                  if (name.includes('Acens') || name.includes('Soluciones')) return '#00a651';
                  return '#8b5cf6';
                };

                const totalAmount = Object.values(providerTotals).reduce((sum, val) => sum + val, 0);

                return Object.entries(providerTotals)
                  .sort(([, a], [, b]) => b - a)
                  .map(([provider, amount], i) => {
                    const percentage = totalAmount > 0 ? (amount / totalAmount * 100) : 0;
                    const color = getProviderColor(provider);
                    const displayName = provider.length > 25 ? provider.substring(0, 22) + '...' : provider;

                    return (
                      <div key={provider} className="flex items-center gap-5 group cursor-pointer animate-fade-in" style={{ animationDelay: `${i * 100}ms` }}>
                        <div
                          className="w-14 h-14 rounded-3xl flex items-center justify-center group-hover:scale-110 group-hover:rotate-6 transition-all shadow-lg border"
                          style={{
                            backgroundColor: `${color}20`,
                            borderColor: `${color}40`,
                            boxShadow: `0 4px 12px ${color}15`
                          }}
                        >
                          <span className="font-black text-lg" style={{ color }}>
                            {provider.substring(0, 1).toUpperCase()}
                          </span>
                        </div>
                        <div className="flex-1">
                          <p className="text-sm font-black text-white group-hover:opacity-80 transition-colors">{displayName}</p>
                          <p className="text-[10px] text-slate-500 font-bold uppercase tracking-widest mt-1">{percentage.toFixed(1)}% del total</p>
                        </div>
                        <div className="text-right">
                          <p className="text-lg font-black text-white">${amount.toLocaleString()}</p>
                          <div className="h-1 w-20 bg-white/10 rounded-full mt-2">
                            <div
                              className="h-full rounded-full transition-all"
                              style={{
                                width: `${percentage}%`,
                                backgroundColor: color
                              }}
                            />
                          </div>
                        </div>
                      </div>
                    );
                  });
              })()}
              {invoices.length === 0 && (
                <div className="text-center py-12 opacity-40">
                  <p className="text-sm font-bold uppercase tracking-widest text-slate-500">Sin datos de proveedores</p>
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Transactions Table: High contrast & Spaced */}
        <div className="glass-panel overflow-hidden mb-10">
          <div className="p-10 border-b border-white/5 flex flex-col md:flex-row justify-between items-start md:items-center gap-6">
            <div>
              <h3 className="text-2xl font-black text-white tracking-tight">Últimas Facturas</h3>
              <p className="text-xs text-slate-500 font-bold uppercase tracking-widest mt-1">Transacciones procesadas recientemente</p>
            </div>
            <div className="flex gap-4">
              <button className="bg-white/5 hover:bg-white/10 text-slate-300 font-bold py-3 px-6 rounded-2xl text-sm transition-all">Exportar XLS</button>
              <button className="bg-violet-600/10 hover:bg-violet-600/20 text-violet-400 font-black py-3 px-6 rounded-2xl text-sm transition-all border border-violet-500/20">HISTORIAL</button>
            </div>
          </div>
          <div className="overflow-x-auto">
            <table className="w-full text-left border-collapse">
              <thead>
                <tr className="text-slate-500 text-[11px] font-black uppercase tracking-[0.3em]">
                  <th className="px-10 py-6">ID</th>
                  <th className="px-10 py-6">Entidad</th>
                  <th className="px-10 py-6">Emisión</th>
                  <th className="px-10 py-6">Importe</th>
                  <th className="px-10 py-6">Estado</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-white/5 text-sm">
                {invoices.length > 0 ? (
                  invoices.slice(0, 5).map((inv) => (
                    <tr key={inv.id} className="hover:bg-white/5 transition-all group cursor-pointer">
                      <td className="px-10 py-6 font-black text-white">#{inv.invoice_number || 'N/A'}</td>
                      <td className="px-10 py-6">
                        <div className="flex items-center gap-4">
                          <div className="w-10 h-10 rounded-2xl bg-gradient-to-br from-white/10 to-transparent flex items-center justify-center font-black text-xs border border-white/5 group-hover:scale-110 transition-transform">
                            {inv.issuer_name ? inv.issuer_name.substring(0, 2).toUpperCase() : '??'}
                          </div>
                          <span className="font-bold text-slate-300 group-hover:text-white transition-colors">{inv.issuer_name || 'Proveedor Desconocido'}</span>
                        </div>
                      </td>
                      <td className="px-10 py-6 font-semibold text-slate-500">{inv.date_issued ? new Date(inv.date_issued).toLocaleDateString(undefined, { day: '2-digit', month: 'short', year: 'numeric' }) : 'Sin fecha'}</td>
                      <td className="px-10 py-6 font-black text-white text-lg">${(inv.total_amount || 0).toLocaleString()}</td>
                      <td className="px-10 py-6">
                        <span className={`px-4 py-1.5 rounded-xl text-[10px] font-black uppercase tracking-[0.1em] ${inv.status === 'PROCESSED' || inv.status === 'processed'
                          ? 'bg-emerald-500/10 text-emerald-400 border border-emerald-500/20'
                          : 'bg-rose-500/10 text-rose-400 border border-rose-500/20'
                          }`}>
                          {inv.status}
                        </span>
                      </td>
                    </tr>
                  ))
                ) : (
                  <tr>
                    <td colSpan={5} className="px-10 py-32 text-center">
                      <div className="flex flex-col items-center gap-6 opacity-40">
                        <div className="p-8 bg-white/5 rounded-full border border-white/5 border-dashed">
                          <FileText size={60} />
                        </div>
                        <p className="text-lg font-black uppercase tracking-widest">Base de datos vacía</p>
                      </div>
                    </td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;
