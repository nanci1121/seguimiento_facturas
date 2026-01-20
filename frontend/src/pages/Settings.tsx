import { useState, useEffect } from 'react';
import { Trash2, Search, AlertTriangle, FileText, Calendar, DollarSign, Building, Eye } from 'lucide-react';
import { invoiceService } from '../services/api';
import { InvoiceDetailModal } from '../components/InvoiceDetailModal';

interface Invoice {
    id: number;
    invoice_number: string;
    issuer_name: string;
    receiver_name: string;
    date_issued: string;
    date_due: string;
    total_amount: number;
    status: string;
    file_type: string;
}

export function Settings() {
    const [invoices, setInvoices] = useState<Invoice[]>([]);
    const [filteredInvoices, setFilteredInvoices] = useState<Invoice[]>([]);
    const [loading, setLoading] = useState(true);
    const [searchTerm, setSearchTerm] = useState('');
    const [deleteModal, setDeleteModal] = useState<{ show: boolean; invoice: Invoice | null }>({
        show: false,
        invoice: null
    });
    const [deleting, setDeleting] = useState(false);
    const [detailModalInvoiceId, setDetailModalInvoiceId] = useState<number | null>(null);

    useEffect(() => {
        loadInvoices();
    }, []);

    useEffect(() => {
        // Filter invoices based on search term
        if (searchTerm.trim() === '') {
            setFilteredInvoices(invoices);
        } else {
            const term = searchTerm.toLowerCase();
            const filtered = invoices.filter(inv =>
                inv.invoice_number?.toLowerCase().includes(term) ||
                inv.issuer_name?.toLowerCase().includes(term) ||
                inv.receiver_name?.toLowerCase().includes(term)
            );
            setFilteredInvoices(filtered);
        }
    }, [searchTerm, invoices]);

    const loadInvoices = async () => {
        try {
            const response = await invoiceService.getAll();
            setInvoices(response.data);
            setFilteredInvoices(response.data);
        } catch (error) {
            console.error('Error loading invoices:', error);
        } finally {
            setLoading(false);
        }
    };

    const handleDeleteClick = (invoice: Invoice) => {
        setDeleteModal({ show: true, invoice });
    };

    const handleDeleteConfirm = async () => {
        if (!deleteModal.invoice) return;

        setDeleting(true);
        try {
            await invoiceService.delete(deleteModal.invoice.id);
            // Remove from local state
            setInvoices(prev => prev.filter(inv => inv.id !== deleteModal.invoice!.id));
            setDeleteModal({ show: false, invoice: null });
            alert('✅ Factura eliminada correctamente');
        } catch (error) {
            console.error('Error deleting invoice:', error);
            alert('❌ Error al eliminar la factura');
        } finally {
            setDeleting(false);
        }
    };

    const handleDeleteCancel = () => {
        setDeleteModal({ show: false, invoice: null });
    };

    return (
        <div className="space-y-8">
            {/* Header */}
            <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-6">
                <div>
                    <h2 className="text-4xl font-black text-white tracking-tighter flex items-center gap-4">
                        <div className="p-3 bg-gradient-to-br from-rose-600 to-orange-500 rounded-2xl">
                            <FileText size={32} />
                        </div>
                        Gestión de Facturas
                    </h2>
                    <p className="text-slate-400 font-medium mt-2">Administra y elimina facturas de la base de datos</p>
                </div>
                <div className="flex items-center gap-4">
                    <div className="glass-panel px-6 py-3 flex items-center gap-3">
                        <FileText className="text-violet-400" size={20} />
                        <span className="font-black text-white text-lg">{invoices.length}</span>
                        <span className="text-slate-400 text-sm font-semibold">Facturas totales</span>
                    </div>
                </div>
            </div>

            {/* Search Bar */}
            <div className="glass-panel p-6">
                <div className="relative">
                    <Search className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-500" size={20} />
                    <input
                        type="text"
                        placeholder="Buscar por número de factura, emisor o receptor..."
                        value={searchTerm}
                        onChange={(e) => setSearchTerm(e.target.value)}
                        className="w-full bg-white/5 border border-white/10 rounded-2xl pl-12 pr-6 py-4 text-sm focus:outline-none focus:ring-2 focus:ring-violet-500/20 transition-all"
                    />
                </div>
                {searchTerm && (
                    <p className="text-sm text-slate-400 mt-3 font-semibold">
                        Mostrando {filteredInvoices.length} de {invoices.length} facturas
                    </p>
                )}
            </div>

            {/* Invoices Table */}
            <div className="glass-panel overflow-hidden">
                <div className="p-6 border-b border-white/5">
                    <h3 className="text-xl font-black text-white">Todas las Facturas</h3>
                    <p className="text-xs text-slate-500 font-bold uppercase tracking-widest mt-1">
                        Haz clic en "Ver Detalles" para gestionar notas y re-procesar
                    </p>
                </div>

                {loading ? (
                    <div className="flex items-center justify-center py-20">
                        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-violet-500"></div>
                    </div>
                ) : filteredInvoices.length > 0 ? (
                    <div className="overflow-x-auto">
                        <table className="w-full text-left border-collapse">
                            <thead>
                                <tr className="text-slate-500 text-[11px] font-black uppercase tracking-[0.3em] border-b border-white/10">
                                    <th className="px-6 py-4">ID</th>
                                    <th className="px-6 py-4">Número</th>
                                    <th className="px-6 py-4">Emisor</th>
                                    <th className="px-6 py-4">Receptor</th>
                                    <th className="px-6 py-4">Fecha Emisión</th>
                                    <th className="px-6 py-4">Fecha Venc.</th>
                                    <th className="px-6 py-4 text-right">Importe</th>
                                    <th className="px-6 py-4">Estado</th>
                                    <th className="px-6 py-4 text-center">Acciones</th>
                                </tr>
                            </thead>
                            <tbody className="divide-y divide-white/5">
                                {filteredInvoices.map((invoice, index) => (
                                    <tr
                                        key={invoice.id}
                                        className="hover:bg-white/5 transition-all group animate-fade-in"
                                        style={{ animationDelay: `${index * 30}ms` }}
                                    >
                                        <td className="px-6 py-5 font-bold text-violet-400">#{invoice.id}</td>
                                        <td className="px-6 py-5">
                                            <div className="flex items-center gap-2">
                                                <FileText size={16} className="text-slate-500" />
                                                <span className="font-semibold text-white">{invoice.invoice_number || 'N/A'}</span>
                                            </div>
                                        </td>
                                        <td className="px-6 py-5">
                                            <div className="flex items-center gap-2">
                                                <Building size={16} className="text-slate-500" />
                                                <span className="font-semibold text-slate-300">{invoice.issuer_name || 'Desconocido'}</span>
                                            </div>
                                        </td>
                                        <td className="px-6 py-5 font-semibold text-slate-400">{invoice.receiver_name || 'N/A'}</td>
                                        <td className="px-6 py-5">
                                            <div className="flex items-center gap-2">
                                                <Calendar size={16} className="text-slate-500" />
                                                <span className="font-semibold text-slate-400">
                                                    {invoice.date_issued ? new Date(invoice.date_issued).toLocaleDateString('es-ES') : 'N/A'}
                                                </span>
                                            </div>
                                        </td>
                                        <td className="px-6 py-5 font-semibold text-slate-400">
                                            {invoice.date_due ? new Date(invoice.date_due).toLocaleDateString('es-ES') : 'N/A'}
                                        </td>
                                        <td className="px-6 py-5 text-right">
                                            <div className="flex items-center justify-end gap-2">
                                                <DollarSign size={16} className="text-emerald-400" />
                                                <span className="font-black text-white text-lg">${invoice.total_amount?.toLocaleString() || '0'}</span>
                                            </div>
                                        </td>
                                        <td className="px-6 py-5">
                                            <span className={`px-3 py-1 rounded-xl text-[10px] font-black uppercase tracking-wider ${invoice.status === 'PROCESSED' || invoice.status === 'processed'
                                                ? 'bg-emerald-500/10 text-emerald-400 border border-emerald-500/20'
                                                : 'bg-amber-500/10 text-amber-400 border border-amber-500/20'
                                                }`}>
                                                {invoice.status}
                                            </span>
                                        </td>
                                        <td className="px-6 py-5">
                                            <div className="flex items-center justify-center gap-2">
                                                <button
                                                    onClick={() => setDetailModalInvoiceId(invoice.id)}
                                                    className="p-2 rounded-xl bg-violet-600/10 hover:bg-violet-600/20 text-violet-400 border border-violet-500/20 transition-all hover:scale-110 active:scale-95"
                                                    title="Ver detalles"
                                                >
                                                    <Eye size={18} />
                                                </button>
                                                <button
                                                    onClick={() => handleDeleteClick(invoice)}
                                                    className="p-2 rounded-xl bg-rose-500/10 hover:bg-rose-500/20 text-rose-400 border border-rose-500/20 transition-all hover:scale-110 active:scale-95"
                                                    title="Eliminar factura"
                                                >
                                                    <Trash2 size={18} />
                                                </button>
                                            </div>
                                        </td>
                                    </tr>
                                ))}
                            </tbody>
                        </table>
                    </div>
                ) : (
                    <div className="text-center py-20 opacity-40">
                        <FileText size={60} className="mx-auto mb-4" />
                        <p className="text-lg font-black uppercase tracking-widest text-slate-500">
                            {searchTerm ? 'No se encontraron facturas' : 'No hay facturas en la base de datos'}
                        </p>
                    </div>
                )}
            </div>

            {/* Delete Confirmation Modal */}
            {deleteModal.show && deleteModal.invoice && (
                <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/80 backdrop-blur-sm animate-fade-in">
                    <div className="glass-panel max-w-md w-full p-8 animate-scale-in">
                        <div className="flex items-center gap-4 mb-6">
                            <div className="p-3 bg-rose-500/20 rounded-2xl">
                                <AlertTriangle className="text-rose-400" size={32} />
                            </div>
                            <div>
                                <h3 className="text-2xl font-black text-white">Confirmar Eliminación</h3>
                                <p className="text-sm text-slate-400 font-semibold mt-1">Esta acción no se puede deshacer</p>
                            </div>
                        </div>

                        <div className="bg-white/5 border border-white/10 rounded-2xl p-6 mb-6 space-y-3">
                            <div className="flex justify-between">
                                <span className="text-slate-400 font-semibold">Número:</span>
                                <span className="text-white font-black">{deleteModal.invoice.invoice_number || 'N/A'}</span>
                            </div>
                            <div className="flex justify-between">
                                <span className="text-slate-400 font-semibold">Emisor:</span>
                                <span className="text-white font-bold">{deleteModal.invoice.issuer_name || 'Desconocido'}</span>
                            </div>
                            <div className="flex justify-between">
                                <span className="text-slate-400 font-semibold">Importe:</span>
                                <span className="text-emerald-400 font-black text-lg">${deleteModal.invoice.total_amount?.toLocaleString() || '0'}</span>
                            </div>
                        </div>

                        <div className="flex gap-4">
                            <button
                                onClick={handleDeleteCancel}
                                disabled={deleting}
                                className="flex-1 bg-white/5 hover:bg-white/10 disabled:opacity-50 text-white font-bold py-3 px-6 rounded-2xl transition-all"
                            >
                                Cancelar
                            </button>
                            <button
                                onClick={handleDeleteConfirm}
                                disabled={deleting}
                                className="flex-1 bg-rose-600 hover:bg-rose-500 disabled:bg-rose-800 disabled:cursor-not-allowed text-white font-black py-3 px-6 rounded-2xl transition-all flex items-center justify-center gap-2"
                            >
                                {deleting ? (
                                    <>
                                        <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white"></div>
                                        Eliminando...
                                    </>
                                ) : (
                                    <>
                                        <Trash2 size={18} />
                                        Eliminar
                                    </>
                                )}
                            </button>
                        </div>
                    </div>
                </div>
            )}

            {/* Invoice Detail Modal */}
            {detailModalInvoiceId && (
                <InvoiceDetailModal
                    invoiceId={detailModalInvoiceId}
                    onClose={() => setDetailModalInvoiceId(null)}
                    onUpdate={loadInvoices}
                />
            )}
        </div>
    );
}
