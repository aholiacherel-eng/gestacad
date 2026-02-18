// =============================================
// AUTO-DISMISS MESSAGES après 4 secondes
// =============================================
document.addEventListener('DOMContentLoaded', function () {
    const messages = document.querySelectorAll('[data-message]');
    messages.forEach(msg => {
        setTimeout(() => {
            msg.style.transition = 'opacity 0.5s ease';
            msg.style.opacity = '0';
            setTimeout(() => msg.remove(), 500);
        }, 4000);
    });
});

// =============================================
// CONFIRMATION SUPPRESSION
// =============================================
function confirmDelete(message) {
    return confirm(message || 'Voulez-vous vraiment supprimer cet élément ?');
}

// =============================================
// CALCUL NOTE FINALE EN TEMPS RÉEL
// =============================================
document.addEventListener('DOMContentLoaded', function () {
    function calculerNote(row) {
        const cc = parseFloat(row.querySelector('[name^="cc_"]')?.value) || null;
        const exam = parseFloat(row.querySelector('[name^="exam_"]')?.value) || null;
        const finaleEl = row.querySelector('.note-finale');
        const mentionEl = row.querySelector('.mention-badge');

        if (!finaleEl) return;

        let finale = null;
        if (cc !== null && exam !== null) {
            finale = (cc * 0.4 + exam * 0.6).toFixed(2);
        } else if (exam !== null) {
            finale = exam.toFixed(2);
        }

        if (finale !== null) {
            finaleEl.textContent = finale;
            const n = parseFloat(finale);

            // Couleur note
            finaleEl.className = 'note-finale font-bold text-lg ' +
                (n >= 10 ? 'text-green-600' : 'text-red-500');

            // Mention
            if (mentionEl) {
                let mention = '';
                let cls = '';
                if (n >= 16) { mention = 'Très Bien'; cls = 'bg-indigo-100 text-indigo-700'; }
                else if (n >= 14) { mention = 'Bien'; cls = 'bg-blue-100 text-blue-700'; }
                else if (n >= 12) { mention = 'Assez Bien'; cls = 'bg-green-100 text-green-700'; }
                else if (n >= 10) { mention = 'Passable'; cls = 'bg-yellow-100 text-yellow-700'; }
                else { mention = 'Insuffisant'; cls = 'bg-red-100 text-red-700'; }

                mentionEl.textContent = mention;
                mentionEl.className = `mention-badge px-2 py-1 rounded text-xs font-medium ${cls}`;
            }
        } else {
            finaleEl.textContent = '-';
            finaleEl.className = 'note-finale font-bold text-lg text-gray-400';
        }
    }

    // Écouter les changements sur chaque ligne
    document.querySelectorAll('tbody tr').forEach(row => {
        const inputs = row.querySelectorAll('input[type="number"]');
        inputs.forEach(input => {
            input.addEventListener('input', () => calculerNote(row));
        });
    });
});

// =============================================
// RECHERCHE EN TEMPS RÉEL (tableau étudiants)
// =============================================
const searchInput = document.getElementById('searchInput');
if (searchInput) {
    searchInput.addEventListener('input', function () {
        const query = this.value.toLowerCase();
        document.querySelectorAll('tbody tr').forEach(row => {
            const text = row.textContent.toLowerCase();
            row.style.display = text.includes(query) ? '' : 'none';
        });
    });
}

// =============================================
// TOOLTIP SIMPLE
// =============================================
document.querySelectorAll('[data-tooltip]').forEach(el => {
    el.addEventListener('mouseenter', function () {
        const tip = document.createElement('div');
        tip.className = 'fixed z-50 bg-gray-800 text-white text-xs px-2 py-1 rounded pointer-events-none';
        tip.textContent = this.dataset.tooltip;
        tip.id = 'tooltip';
        document.body.appendChild(tip);
    });
    el.addEventListener('mousemove', function (e) {
        const tip = document.getElementById('tooltip');
        if (tip) {
            tip.style.left = e.clientX + 12 + 'px';
            tip.style.top = e.clientY + 12 + 'px';
        }
    });
    el.addEventListener('mouseleave', function () {
        document.getElementById('tooltip')?.remove();
    });
});