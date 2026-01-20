import { useState } from 'react';
import { LayoutDashboard, FileText, Bell, Search, Settings, PieChart, Wallet, ShoppingCart } from 'lucide-react';
import { ThemeToggle } from './components/ThemeToggle';
import { Dashboard } from './pages/Dashboard';
import { Reports } from './pages/Reports';
import { Settings as SettingsPage } from './pages/Settings';
import './styles/main.css';

type Page = 'dashboard' | 'income' | 'expenses' | 'reports' | 'settings';

function App() {
  const [currentPage, setCurrentPage] = useState<Page>('dashboard');

  const renderPage = () => {
    switch (currentPage) {
      case 'dashboard':
        return <Dashboard />;
      case 'reports':
        return <Reports />;
      case 'income':
        return (
          <div className="flex items-center justify-center h-full">
            <div className="text-center">
              <Wallet size={80} className="mx-auto mb-6 text-violet-400 opacity-50" />
              <h2 className="text-3xl font-black text-white mb-2">Página de Ingresos</h2>
              <p className="text-slate-400">Esta página está en desarrollo</p>
            </div>
          </div>
        );
      case 'expenses':
        return (
          <div className="flex items-center justify-center h-full">
            <div className="text-center">
              <ShoppingCart size={80} className="mx-auto mb-6 text-violet-400 opacity-50" />
              <h2 className="text-3xl font-black text-white mb-2">Página de Gastos</h2>
              <p className="text-slate-400">Esta página está en desarrollo</p>
            </div>
          </div>
        );
      case 'settings':
        return <SettingsPage />;
      default:
        return <Dashboard />;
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

          <button
            onClick={() => setCurrentPage('dashboard')}
            className={`w-full flex items-center justify-center lg:justify-start gap-4 px-4 py-4 rounded-2xl transition-all group ${currentPage === 'dashboard'
              ? 'bg-violet-600/10 border border-violet-500/20 text-violet-400'
              : 'text-slate-500 hover:text-white hover:bg-white/5'
              }`}
          >
            <LayoutDashboard size={20} className="group-hover:scale-110 transition-transform" />
            <span className="font-bold hidden lg:inline pt-0.5">Visión General</span>
          </button>

          <button
            onClick={() => setCurrentPage('income')}
            className={`w-full flex items-center justify-center lg:justify-start gap-4 px-4 py-4 rounded-2xl transition-all group ${currentPage === 'income'
              ? 'bg-violet-600/10 border border-violet-500/20 text-violet-400'
              : 'text-slate-500 hover:text-white hover:bg-white/5'
              }`}
          >
            <Wallet size={20} className="group-hover:translate-x-1 transition-transform" />
            <span className="font-semibold hidden lg:inline">Ingresos</span>
          </button>

          <button
            onClick={() => setCurrentPage('expenses')}
            className={`w-full flex items-center justify-center lg:justify-start gap-4 px-4 py-4 rounded-2xl transition-all group ${currentPage === 'expenses'
              ? 'bg-violet-600/10 border border-violet-500/20 text-violet-400'
              : 'text-slate-500 hover:text-white hover:bg-white/5'
              }`}
          >
            <ShoppingCart size={20} className="group-hover:translate-x-1 transition-transform" />
            <span className="font-semibold hidden lg:inline">Gastos</span>
          </button>

          <div className="pt-8 hidden lg:block border-t border-white/5 mt-8">
            <p className="text-[10px] font-black uppercase tracking-[0.3em] text-slate-500 mb-6 px-4">Herramientas</p>
          </div>

          <button
            onClick={() => setCurrentPage('reports')}
            className={`w-full flex items-center justify-center lg:justify-start gap-4 px-4 py-4 rounded-2xl transition-all group ${currentPage === 'reports'
              ? 'bg-violet-600/10 border border-violet-500/20 text-violet-400'
              : 'text-slate-500 hover:text-white hover:bg-white/5'
              }`}
          >
            <PieChart size={20} />
            <span className="font-semibold hidden lg:inline">Reportes</span>
          </button>

          <button
            onClick={() => setCurrentPage('settings')}
            className={`w-full flex items-center justify-center lg:justify-start gap-4 px-4 py-4 rounded-2xl transition-all group ${currentPage === 'settings'
              ? 'bg-violet-600/10 border border-violet-500/20 text-violet-400'
              : 'text-slate-500 hover:text-white hover:bg-white/5'
              }`}
          >
            <Settings size={20} />
            <span className="font-semibold hidden lg:inline">Ajustes</span>
          </button>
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
            <h2 className="text-4xl font-black text-white tracking-tighter">
              {currentPage === 'dashboard' && 'Dashboard de Facturas'}
              {currentPage === 'income' && 'Gestión de Ingresos'}
              {currentPage === 'expenses' && 'Gestión de Gastos'}
              {currentPage === 'reports' && 'Reportes y Análisis'}
              {currentPage === 'settings' && 'Configuración'}
            </h2>
            <p className="text-slate-400 font-medium mt-1">
              {currentPage === 'dashboard' && 'Control y gestión de facturas de proveedores.'}
              {currentPage === 'income' && 'Seguimiento de ingresos y facturación.'}
              {currentPage === 'expenses' && 'Control de gastos y proveedores.'}
              {currentPage === 'reports' && 'Análisis detallado y tendencias.'}
              {currentPage === 'settings' && 'Configuración del sistema.'}
            </p>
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
          </div>
        </header>

        {renderPage()}
      </main>
    </div>
  );
}

export default App;
