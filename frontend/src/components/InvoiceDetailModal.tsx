import { useState, useEffect } from 'react';
import { X, FileText, Calendar, DollarSign, Building, User, Hash, RefreshCw, MessageSquare, Plus, Edit2, Trash2, Save } from 'lucide-react';
import { invoiceService, noteService } from '../services/api';

interface Invoice {
    id: number;
    invoice_number: string;
    issuer_name: string;
    issuer_tax_id: string;
    receiver_name: string;
    receiver_tax_id: string;
    date_issued: string;
    date_due: string;
    subtotal: number;
    tax_amount: number;
    total_amount: number;
    currency: string;
    status: string;
    file_type: string;
    reprocessed_count: number;
    notes: Note[];
}

interface Note {
    id: number;
    invoice_id: number;
    content: string;
    created_by: string;
    date_created: string;
    date_updated: string;
}

interface Props {
    invoiceId: number;
    onClose: () => void;
    onUpdate?: () => void;
}

export function InvoiceDetailModal({ invoiceId, onClose, onUpdate }: Props) {
    const [invoice, setInvoice] = useState<Invoice | null>(null);
    const [loading, setLoading] = useState(true);
    const [reprocessing, setReprocessing] = useState(false);

    // Notes state
    const [notes, setNotes] = useState<Note[]>([]);
    const [newNoteContent, setNewNoteContent] = useState('');
    const [editingNoteId, setEditingNoteId] = useState<number | null>(null);
    const [editingContent, setEditingContent] = useState('');
    const [savingNote, setSavingNote] = useState(false);

    useEffect(() => {
        loadInvoiceDetails();
    }, [invoiceId]);

    const loadInvoiceDetails = async () => {
        try {
            const response = await invoiceService.getById(invoiceId);
            setInvoice(response.data);
            setNotes(response.data.notes || []);
        } catch (error) {
            console.error('Error loading invoice details:', error);
            alert('❌ Error al cargar los detalles de la factura');
        } finally {
            setLoading(false);
        }
    };

    const handleReprocess = async () => {
        if (!confirm('¿Estás seguro de que quieres re-procesar esta factura? Esto volverá a extraer los datos del archivo original.')) {
            return;
        }

        setReprocessing(true);
        try {
            const response = await invoiceService.reprocess(invoiceId);
            setInvoice(response.data);
            alert('✅ Factura re-procesada correctamente');
            onUpdate?.();
        } catch (error: any) {
            console.error('Error reprocessing invoice:', error);
            alert(`❌ Error al re-procesar: ${error.response?.data?.detail || 'Error desconocido'}`);
        } finally {
            setReprocessing(false);
        }
    };

    const handleAddNote = async () => {
        if (!newNoteContent.trim()) return;

        setSavingNote(true);
        try {
            const response = await noteService.create(invoiceId, newNoteContent);
            setNotes([...notes, response.data]);
            setNewNoteContent('');
            alert('✅ Nota añadida correctamente');
        } catch (error) {
            console.error('Error adding note:', error);
            alert('❌ Error al añadir la nota');
        } finally {
            setSavingNote(false);
        }
    };

    const handleEditNote = (note: Note) => {
        setEditingNoteId(note.id);
        setEditingContent(note.content);
    };

    const handleSaveEdit = async (noteId: number) => {
        if (!editingContent.trim()) return;

        setSavingNote(true);
        try {
            const response = await noteService.update(noteId, editingContent);
            setNotes(notes.map(n => n.id === noteId ? response.data : n));
            setEditingNoteId(null);
            setEditingContent('');
            alert('✅ Nota actualizada correctamente');
        } catch (error) {
            console.error('Error updating note:', error);
            alert('❌ Error al actualizar la nota');
        } finally {
            setSavingNote(false);
        }
    };

    const handleDeleteNote = async (noteId: number) => {
        if (!confirm('¿Estás seguro de que quieres eliminar esta nota?')) return;

        try {
            await noteService.delete(noteId);
            setNotes(notes.filter(n => n.id !== noteId));
            alert('✅ Nota eliminada correctamente');
        } catch (error) {
            console.error('Error deleting note:', error);
            alert('❌ Error al eliminar la nota');
        }
    };

    if (loading) {
        return (
            <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/80 backdrop-blur-sm">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-violet-500"></div>
            </div>
        );
    }

    if (!invoice) {
        return null;
    }

    return (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/80 backdrop-blur-sm animate-fade-in overflow-y-auto">
            <div className="glass-panel max-w-4xl w-full my-8 animate-scale-in max-h-[90vh] overflow-y-auto custom-scrollbar">
                {/* Header */}
                <div className="sticky top-0 bg-slate-900/95 backdrop-blur-md p-6 border-b border-white/10 flex justify-between items-start z-10">
                    <div>
                        <h2 className="text-3xl font-black text-white flex items-center gap-3">
                            <FileText className="text-violet-400" size={32} />
                            Detalles de Factura
                        </h2>
                        <p className="text-slate-400 font-semibold mt-1">#{invoice.invoice_number || 'N/A'}</p>
                    </div>
                    <button
                        onClick={onClose}
                        className="p-2 rounded-xl bg-white/5 hover:bg-white/10 transition-all"
                    >
                        <X size={24} />
                    </button>
                </div>

                {/* Content */}
                <div className="p-6 space-y-6">
                    {/* Invoice Information */}
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                        {/* Left Column */}
                        <div className="space-y-4">
                            <div className="bg-white/5 border border-white/10 rounded-2xl p-4">
                                <div className="flex items-center gap-2 mb-2">
                                    <Building className="text-violet-400" size={18} />
                                    <span className="text-xs font-black uppercase tracking-wider text-slate-500">Emisor</span>
                                </div>
                                <p className="text-white font-bold text-lg">{invoice.issuer_name || 'Desconocido'}</p>
                                <p className="text-slate-400 text-sm font-semibold">{invoice.issuer_tax_id || 'N/A'}</p>
                            </div>

                            <div className="bg-white/5 border border-white/10 rounded-2xl p-4">
                                <div className="flex items-center gap-2 mb-2">
                                    <User className="text-cyan-400" size={18} />
                                    <span className="text-xs font-black uppercase tracking-wider text-slate-500">Receptor</span>
                                </div>
                                <p className="text-white font-bold text-lg">{invoice.receiver_name || 'N/A'}</p>
                                <p className="text-slate-400 text-sm font-semibold">{invoice.receiver_tax_id || 'N/A'}</p>
                            </div>

                            <div className="bg-white/5 border border-white/10 rounded-2xl p-4">
                                <div className="flex items-center gap-2 mb-2">
                                    <Calendar className="text-emerald-400" size={18} />
                                    <span className="text-xs font-black uppercase tracking-wider text-slate-500">Fechas</span>
                                </div>
                                <div className="space-y-2">
                                    <div className="flex justify-between">
                                        <span className="text-slate-400 text-sm">Emisión:</span>
                                        <span className="text-white font-semibold">
                                            {invoice.date_issued ? new Date(invoice.date_issued).toLocaleDateString('es-ES') : 'N/A'}
                                        </span>
                                    </div>
                                    <div className="flex justify-between">
                                        <span className="text-slate-400 text-sm">Vencimiento:</span>
                                        <span className="text-white font-semibold">
                                            {invoice.date_due ? new Date(invoice.date_due).toLocaleDateString('es-ES') : 'N/A'}
                                        </span>
                                    </div>
                                </div>
                            </div>
                        </div>

                        {/* Right Column */}
                        <div className="space-y-4">
                            <div className="bg-gradient-to-br from-violet-600/20 to-cyan-600/20 border border-violet-500/30 rounded-2xl p-6">
                                <div className="flex items-center gap-2 mb-4">
                                    <DollarSign className="text-emerald-400" size={24} />
                                    <span className="text-xs font-black uppercase tracking-wider text-slate-300">Importes</span>
                                </div>
                                <div className="space-y-3">
                                    <div className="flex justify-between items-center">
                                        <span className="text-slate-300 font-semibold">Subtotal:</span>
                                        <span className="text-white font-bold text-lg">${invoice.subtotal?.toLocaleString() || '0'}</span>
                                    </div>
                                    <div className="flex justify-between items-center">
                                        <span className="text-slate-300 font-semibold">Impuestos:</span>
                                        <span className="text-white font-bold text-lg">${invoice.tax_amount?.toLocaleString() || '0'}</span>
                                    </div>
                                    <div className="h-px bg-white/20 my-2"></div>
                                    <div className="flex justify-between items-center">
                                        <span className="text-white font-black text-lg">TOTAL:</span>
                                        <span className="text-emerald-400 font-black text-2xl">${invoice.total_amount?.toLocaleString() || '0'}</span>
                                    </div>
                                    <p className="text-xs text-slate-400 text-right">{invoice.currency || 'MXN'}</p>
                                </div>
                            </div>

                            <div className="bg-white/5 border border-white/10 rounded-2xl p-4">
                                <div className="flex items-center gap-2 mb-3">
                                    <Hash className="text-rose-400" size={18} />
                                    <span className="text-xs font-black uppercase tracking-wider text-slate-500">Metadata</span>
                                </div>
                                <div className="space-y-2">
                                    <div className="flex justify-between">
                                        <span className="text-slate-400 text-sm">Estado:</span>
                                        <span className={`px-3 py-1 rounded-xl text-[10px] font-black uppercase ${invoice.status === 'PROCESSED'
                                                ? 'bg-emerald-500/10 text-emerald-400 border border-emerald-500/20'
                                                : 'bg-amber-500/10 text-amber-400 border border-amber-500/20'
                                            }`}>
                                            {invoice.status}
                                        </span>
                                    </div>
                                    <div className="flex justify-between">
                                        <span className="text-slate-400 text-sm">Tipo archivo:</span>
                                        <span className="text-white font-semibold uppercase">{invoice.file_type}</span>
                                    </div>
                                    <div className="flex justify-between">
                                        <span className="text-slate-400 text-sm">Re-procesado:</span>
                                        <span className="text-violet-400 font-black">{invoice.reprocessed_count} veces</span>
                                    </div>
                                </div>
                            </div>

                            <button
                                onClick={handleReprocess}
                                disabled={reprocessing}
                                className="w-full bg-violet-600 hover:bg-violet-500 disabled:bg-violet-800 disabled:cursor-not-allowed text-white font-black py-3 px-6 rounded-2xl transition-all flex items-center justify-center gap-2"
                            >
                                {reprocessing ? (
                                    <>
                                        <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white"></div>
                                        Re-procesando...
                                    </>
                                ) : (
                                    <>
                                        <RefreshCw size={20} />
                                        Re-procesar Factura
                                    </>
                                )}
                            </button>
                        </div>
                    </div>

                    {/* Notes Section */}
                    <div className="border-t border-white/10 pt-6">
                        <div className="flex items-center gap-3 mb-4">
                            <MessageSquare className="text-cyan-400" size={24} />
                            <h3 className="text-2xl font-black text-white">Notas y Comentarios</h3>
                            <span className="text-slate-500 text-sm font-semibold">({notes.length})</span>
                        </div>

                        {/* Add New Note */}
                        <div className="bg-white/5 border border-white/10 rounded-2xl p-4 mb-4">
                            <textarea
                                value={newNoteContent}
                                onChange={(e) => setNewNoteContent(e.target.value)}
                                placeholder="Escribe una nueva nota..."
                                className="w-full bg-white/5 border border-white/10 rounded-xl px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-violet-500/20 transition-all resize-none"
                                rows={3}
                            />
                            <div className="flex justify-end mt-3">
                                <button
                                    onClick={handleAddNote}
                                    disabled={!newNoteContent.trim() || savingNote}
                                    className="bg-violet-600 hover:bg-violet-500 disabled:bg-gray-600 disabled:cursor-not-allowed text-white font-bold py-2 px-6 rounded-xl transition-all flex items-center gap-2"
                                >
                                    <Plus size={18} />
                                    Añadir Nota
                                </button>
                            </div>
                        </div>

                        {/* Notes List */}
                        <div className="space-y-3">
                            {notes.length > 0 ? (
                                notes.map((note) => (
                                    <div key={note.id} className="bg-white/5 border border-white/10 rounded-2xl p-4 hover:bg-white/10 transition-all">
                                        {editingNoteId === note.id ? (
                                            <div>
                                                <textarea
                                                    value={editingContent}
                                                    onChange={(e) => setEditingContent(e.target.value)}
                                                    className="w-full bg-white/5 border border-white/10 rounded-xl px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-violet-500/20 transition-all resize-none mb-3"
                                                    rows={3}
                                                />
                                                <div className="flex gap-2">
                                                    <button
                                                        onClick={() => handleSaveEdit(note.id)}
                                                        disabled={savingNote}
                                                        className="bg-emerald-600 hover:bg-emerald-500 disabled:bg-gray-600 text-white font-bold py-2 px-4 rounded-xl transition-all flex items-center gap-2 text-sm"
                                                    >
                                                        <Save size={16} />
                                                        Guardar
                                                    </button>
                                                    <button
                                                        onClick={() => {
                                                            setEditingNoteId(null);
                                                            setEditingContent('');
                                                        }}
                                                        className="bg-white/5 hover:bg-white/10 text-white font-bold py-2 px-4 rounded-xl transition-all text-sm"
                                                    >
                                                        Cancelar
                                                    </button>
                                                </div>
                                            </div>
                                        ) : (
                                            <>
                                                <p className="text-white font-semibold mb-2">{note.content}</p>
                                                <div className="flex justify-between items-center">
                                                    <div className="text-xs text-slate-500">
                                                        <span className="font-semibold">{note.created_by}</span>
                                                        {' • '}
                                                        <span>{new Date(note.date_created).toLocaleString('es-ES')}</span>
                                                    </div>
                                                    <div className="flex gap-2">
                                                        <button
                                                            onClick={() => handleEditNote(note)}
                                                            className="p-2 rounded-lg bg-white/5 hover:bg-white/10 text-cyan-400 transition-all"
                                                            title="Editar nota"
                                                        >
                                                            <Edit2 size={16} />
                                                        </button>
                                                        <button
                                                            onClick={() => handleDeleteNote(note.id)}
                                                            className="p-2 rounded-lg bg-rose-500/10 hover:bg-rose-500/20 text-rose-400 transition-all"
                                                            title="Eliminar nota"
                                                        >
                                                            <Trash2 size={16} />
                                                        </button>
                                                    </div>
                                                </div>
                                            </>
                                        )}
                                    </div>
                                ))
                            ) : (
                                <div className="text-center py-8 opacity-40">
                                    <MessageSquare size={48} className="mx-auto mb-3 text-slate-500" />
                                    <p className="text-sm font-bold uppercase tracking-widest text-slate-500">Sin notas todavía</p>
                                </div>
                            )}
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}
