/*
 * ASTBA - Responsable JavaScript Logic
 * Consolidates Dashboard, Formations, Affectations, and Suivi logic.
 * Handles shared functionality (Sidebar, Logout) and page-specific initializations.
 */

// Shared Data
const levelColors = ['linear-gradient(135deg,#3b82f6,#1d4ed8)', 'linear-gradient(135deg,#10B981,#059669)', 'linear-gradient(135deg,#f59e0b,#d97706)', 'linear-gradient(135deg,#8B5CF6,#7c3aed)'];

// Shared Utility Functions
function checkWidth() {
    const menuBtn = document.getElementById('menuBtn');
    if (menuBtn) {
        menuBtn.style.display = window.innerWidth < 1024 ? 'flex' : 'none';
    }
}

function formatDate(d) {
    if (!d) return '';
    return new Date(d).toLocaleDateString('fr-FR', { day: '2-digit', month: 'short', year: 'numeric' });
}

function showNotification(msg, type) {
    const n = document.createElement('div');
    const colors = { success: 'notification-success', info: 'notification-info', error: 'notification-error', warning: 'notification-warning' };
    const colorClass = colors[type] || 'notification-info';

    n.className = `notification ${colorClass}`;

    let iconName = 'info';
    if (type === 'success') iconName = 'check-circle';
    else if (type === 'error') iconName = 'alert-circle';
    else if (type === 'warning') iconName = 'alert-triangle';

    n.innerHTML = `<i data-lucide="${iconName}" style="width:20px;height:20px;"></i><span>${msg}</span>`;
    document.body.appendChild(n);

    if (window.lucide) lucide.createIcons();

    // Animation
    setTimeout(() => n.classList.add('show'), 100);
    setTimeout(() => {
        n.classList.remove('show');
        setTimeout(() => n.remove(), 300);
    }, 3000);
}

// Ensure functions accessible globally for onclick handlers
window.toggleSidebar = function () {
    const sidebar = document.getElementById('sidebar');
    const overlay = document.getElementById('sidebarOverlay');
    if (sidebar) sidebar.classList.toggle('open');
    if (overlay) overlay.classList.toggle('show');
};

window.logout = function () {
    if (confirm('Voulez-vous vraiment vous déconnecter?')) {
        window.location.href = '/auth/login';
    }
};

/* ==========================================
   Page Initializers
   ========================================== */
document.addEventListener('DOMContentLoaded', () => {
    if (window.lucide) lucide.createIcons();

    // Shared Init
    checkWidth();
    window.addEventListener('resize', checkWidth);

    // Page Specific Init
    if (document.getElementById('presenceChart')) initDashboard();
    if (document.getElementById('formationsList')) initFormations();
    if (document.getElementById('affectationsTableBody')) initAffectations();
    if (document.getElementById('studentsTableBody')) initSuivi();
});


/* ==========================================
   Dashboard Logic
   ========================================== */
function initDashboard() {
    console.log('Initializing Dashboard');

    // View affectation helper
    window.viewAffectation = function (id) {
        window.location.href = '/responsable/affectations?id=' + id;
    };

    // Bar Chart
    const presenceEl = document.getElementById('presenceChart');
    if (presenceEl) {
        const presenceCtx = presenceEl.getContext('2d');
        new Chart(presenceCtx, {
            type: 'bar',
            data: {
                labels: ['Dev Web', 'Data Science', 'Leadership', 'UX Design', 'Marketing', 'Finance'],
                datasets: [{
                    label: 'Taux de présence (%)',
                    data: [92, 88, 85, 90, 78, 82],
                    backgroundColor: [
                        'rgba(30, 58, 138, 0.9)', 'rgba(30, 58, 138, 0.8)', 'rgba(30, 58, 138, 0.7)',
                        'rgba(30, 58, 138, 0.6)', 'rgba(30, 58, 138, 0.5)', 'rgba(30, 58, 138, 0.4)'
                    ],
                    borderRadius: 8,
                    borderSkipped: false,
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } },
                scales: {
                    y: { beginAtZero: true, max: 100, grid: { color: 'rgba(0,0,0,0.05)' }, ticks: { callback: v => v + '%' } },
                    x: { grid: { display: false } }
                }
            }
        });
    }

    // Pie Chart
    const pieEl = document.getElementById('formateursPieChart');
    if (pieEl) {
        const pieCtx = pieEl.getContext('2d');
        new Chart(pieCtx, {
            type: 'doughnut',
            data: {
                labels: ['Affectés', 'Non affectés'],
                datasets: [{
                    data: [18, 6],
                    backgroundColor: ['#1E3A8A', '#E5E7EB'],
                    borderWidth: 0,
                    cutout: '70%'
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } }
            }
        });
    }
}


/* ==========================================
   Formations Logic
   ========================================== */
let formations = [
    {
        id: 1, nom: "Développement Web Full Stack", description: "Formation complète sur le développement web moderne", dateCreation: "2024-01-10", statut: "actif",
        niveaux: [
            { nom: "Niveau 1: Fondamentaux HTML/CSS", seances: [{ titre: "Introduction au Web", date: "2024-02-01" }, { titre: "Structure HTML5", date: "2024-02-08" }, { titre: "Sélecteurs CSS", date: "2024-02-15" }, { titre: "Box Model", date: "2024-02-22" }, { titre: "Flexbox", date: "2024-03-01" }, { titre: "Grid Layout", date: "2024-03-08" }] },
            { nom: "Niveau 2: JavaScript Basique", seances: [{ titre: "Variables et Types", date: "2024-03-15" }, { titre: "Conditions et Boucles", date: "2024-03-22" }, { titre: "Fonctions", date: "2024-03-29" }, { titre: "Tableaux et Objets", date: "2024-04-05" }, { titre: "DOM Manipulation", date: "2024-04-12" }, { titre: "Événements", date: "2024-04-19" }] },
            { nom: "Niveau 3: JavaScript Avancé", seances: [{ titre: "ES6+ Features", date: "2024-04-26" }, { titre: "Promises et Async", date: "2024-05-03" }, { titre: "Modules JS", date: "2024-05-10" }, { titre: "API Fetch", date: "2024-05-17" }, { titre: "JSON et Storage", date: "2024-05-24" }, { titre: "Intro React", date: "2024-05-31" }] },
            { nom: "Niveau 4: Backend & BDD", seances: [{ titre: "Node.js Basics", date: "2024-06-07" }, { titre: "Express Framework", date: "2024-06-14" }, { titre: "MongoDB Intro", date: "2024-06-21" }, { titre: "CRUD Operations", date: "2024-06-28" }, { titre: "Auth JWT", date: "2024-07-05" }, { titre: "Déploiement", date: "2024-07-12" }] }
        ]
    },
    {
        id: 2, nom: "Data Science & Machine Learning", description: "Maîtrisez l'analyse de données et les algorithmes ML", dateCreation: "2024-01-15", statut: "actif",
        niveaux: [
            { nom: "Niveau 1: Python", seances: [{ titre: "Python Basics", date: "2024-02-05" }, { titre: "Structures", date: "2024-02-12" }, { titre: "Fonctions", date: "2024-02-19" }, { titre: "NumPy", date: "2024-02-26" }, { titre: "Pandas", date: "2024-03-04" }, { titre: "Cleaning", date: "2024-03-11" }] },
            { nom: "Niveau 2: Visualisation", seances: [{ titre: "Matplotlib", date: "2024-03-18" }, { titre: "Graphiques", date: "2024-03-25" }, { titre: "Seaborn", date: "2024-04-01" }, { titre: "Plotly", date: "2024-04-08" }, { titre: "Dashboards", date: "2024-04-15" }, { titre: "Storytelling", date: "2024-04-22" }] },
            { nom: "Niveau 3: Statistiques", seances: [{ titre: "Descriptives", date: "2024-04-29" }, { titre: "Probabilités", date: "2024-05-06" }, { titre: "Tests", date: "2024-05-13" }, { titre: "Régression", date: "2024-05-20" }, { titre: "ANOVA", date: "2024-05-27" }, { titre: "A/B Testing", date: "2024-06-03" }] },
            { nom: "Niveau 4: Machine Learning", seances: [{ titre: "ML Workflow", date: "2024-06-10" }, { titre: "Classification", date: "2024-06-17" }, { titre: "Arbres", date: "2024-06-24" }, { titre: "SVM/KNN", date: "2024-07-01" }, { titre: "Clustering", date: "2024-07-08" }, { titre: "Deep Learning", date: "2024-07-15" }] }
        ]
    },
    {
        id: 3, nom: "Leadership et Management", description: "Développez vos compétences en gestion d'équipe", dateCreation: "2024-02-01", statut: "actif",
        niveaux: [
            { nom: "Niveau 1: Fondamentaux", seances: [{ titre: "Styles Leadership", date: "2024-03-01" }, { titre: "Communication", date: "2024-03-08" }, { titre: "Intelligence Émotionnelle", date: "2024-03-15" }, { titre: "Gestion Stress", date: "2024-03-22" }, { titre: "Prise Décision", date: "2024-03-29" }, { titre: "Conflits", date: "2024-04-05" }] },
            { nom: "Niveau 2: Équipe", seances: [{ titre: "Construction Équipe", date: "2024-04-12" }, { titre: "Motivation", date: "2024-04-19" }, { titre: "Délégation", date: "2024-04-26" }, { titre: "Feedback", date: "2024-05-03" }, { titre: "Coaching", date: "2024-05-10" }, { titre: "Changement", date: "2024-05-17" }] },
            { nom: "Niveau 3: Stratégie", seances: [{ titre: "Vision Mission", date: "2024-05-24" }, { titre: "Planification", date: "2024-05-31" }, { titre: "KPIs", date: "2024-06-07" }, { titre: "Innovation", date: "2024-06-14" }, { titre: "Digital", date: "2024-06-21" }, { titre: "Projet", date: "2024-06-28" }] },
            { nom: "Niveau 4: Excellence", seances: [{ titre: "Transformationnel", date: "2024-07-05" }, { titre: "Culture", date: "2024-07-12" }, { titre: "Stakeholders", date: "2024-07-19" }, { titre: "Négociation", date: "2024-07-26" }, { titre: "Présentation", date: "2024-08-02" }, { titre: "Succession", date: "2024-08-09" }] }
        ]
    },
    {
        id: 4, nom: "Design UX/UI", description: "Créez des interfaces utilisateur modernes", dateCreation: "2024-02-10", statut: "inactif",
        niveaux: [
            { nom: "Niveau 1: UX", seances: [{ titre: "Intro UX", date: "2024-03-05" }, { titre: "Recherche", date: "2024-03-12" }, { titre: "Personas", date: "2024-03-19" }, { titre: "User Journey", date: "2024-03-26" }, { titre: "Wireframing", date: "2024-04-02" }, { titre: "Prototypage", date: "2024-04-09" }] },
            { nom: "Niveau 2: UI", seances: [{ titre: "Principes Design", date: "2024-04-16" }, { titre: "Typographie", date: "2024-04-23" }, { titre: "Couleurs", date: "2024-04-30" }, { titre: "Iconographie", date: "2024-05-07" }, { titre: "Layout", date: "2024-05-14" }, { titre: "Design Systems", date: "2024-05-21" }] },
            { nom: "Niveau 3: Outils", seances: [{ titre: "Figma Basics", date: "2024-05-28" }, { titre: "Composants", date: "2024-06-04" }, { titre: "Auto Layout", date: "2024-06-11" }, { titre: "Prototyping", date: "2024-06-18" }, { titre: "Collaboration", date: "2024-06-25" }, { titre: "Handoff", date: "2024-07-02" }] },
            { nom: "Niveau 4: Avancé", seances: [{ titre: "Motion", date: "2024-07-09" }, { titre: "Micro-interactions", date: "2024-07-16" }, { titre: "Accessibilité", date: "2024-07-23" }, { titre: "Tests User", date: "2024-07-30" }, { titre: "Mobile", date: "2024-08-06" }, { titre: "Portfolio", date: "2024-08-13" }] }
        ]
    },
    {
        id: 5, nom: "Marketing Digital", description: "Stratégies pour réussir dans le marketing numérique", dateCreation: "2024-02-15", statut: "actif",
        niveaux: [
            { nom: "Niveau 1: Fondamentaux", seances: [{ titre: "Intro Marketing", date: "2024-03-10" }, { titre: "Stratégie", date: "2024-03-17" }, { titre: "Buyer Personas", date: "2024-03-24" }, { titre: "Funnel", date: "2024-03-31" }, { titre: "Content", date: "2024-04-07" }, { titre: "SEO", date: "2024-04-14" }] },
            { nom: "Niveau 2: Social", seances: [{ titre: "Social Media", date: "2024-04-21" }, { titre: "Facebook/IG", date: "2024-04-28" }, { titre: "LinkedIn", date: "2024-05-05" }, { titre: "TikTok/YT", date: "2024-05-12" }, { titre: "Community", date: "2024-05-19" }, { titre: "Influence", date: "2024-05-26" }] },
            { nom: "Niveau 3: Ads", seances: [{ titre: "Google Ads", date: "2024-06-02" }, { titre: "Facebook Ads", date: "2024-06-09" }, { titre: "Retargeting", date: "2024-06-16" }, { titre: "Optimisation", date: "2024-06-23" }, { titre: "Budget ROI", date: "2024-06-30" }, { titre: "A/B Testing", date: "2024-07-07" }] },
            { nom: "Niveau 4: Analytics", seances: [{ titre: "Google Analytics", date: "2024-07-14" }, { titre: "KPIs", date: "2024-07-21" }, { titre: "Dashboards", date: "2024-07-28" }, { titre: "Attribution", date: "2024-08-04" }, { titre: "Reporting", date: "2024-08-11" }, { titre: "Growth", date: "2024-08-18" }] }
        ]
    }
];

let expandedFormation = null;
let formationToDelete = null;

function initFormations() {
    console.log('Initializing Formations');
    renderFormations();

    // Attach globals
    window.toggleExpand = function (id) {
        expandedFormation = expandedFormation === id ? null : id;
        renderFormations();
    };

    window.filterFormations = function () { renderFormations(); };

    window.openAddModal = function () {
        if (!document.getElementById('formationModal')) return;
        document.getElementById('modalTitle').textContent = 'Nouvelle Formation';
        document.getElementById('formationId').value = '';
        document.getElementById('formationName').value = '';
        document.getElementById('formationDesc').value = '';
        document.getElementById('formationDate').value = new Date().toISOString().split('T')[0];
        document.getElementById('formationStatus').value = 'actif';
        document.getElementById('formationModal').classList.add('show');
        if (window.lucide) lucide.createIcons();
    };

    window.openEditModal = function (id) {
        const f = formations.find(x => x.id === id);
        if (!f) return;
        document.getElementById('modalTitle').textContent = 'Modifier la Formation';
        document.getElementById('formationId').value = id;
        document.getElementById('formationName').value = f.nom;
        document.getElementById('formationDesc').value = f.description;
        document.getElementById('formationDate').value = f.dateCreation;
        document.getElementById('formationStatus').value = f.statut;
        document.getElementById('formationModal').classList.add('show');
        if (window.lucide) lucide.createIcons();
    };

    window.closeModal = function () {
        const modal = document.getElementById('formationModal');
        if (modal) modal.classList.remove('show');
    };

    window.saveFormation = function () {
        const id = document.getElementById('formationId').value;
        const nom = document.getElementById('formationName').value;
        const desc = document.getElementById('formationDesc').value;
        const date = document.getElementById('formationDate').value;
        const status = document.getElementById('formationStatus').value;

        if (!nom) { showNotification('Veuillez saisir un nom', 'error'); return; }

        if (id) {
            const f = formations.find(x => x.id === parseInt(id));
            if (f) {
                f.nom = nom; f.description = desc; f.dateCreation = date; f.statut = status;
                showNotification('Formation modifiée', 'success');
            }
        } else {
            formations.unshift({
                id: Date.now(), nom, description: desc, dateCreation: date, statut: status,
                niveaux: [1, 2, 3, 4].map(n => ({ nom: `Niveau ${n}`, seances: [1, 2, 3, 4, 5, 6].map(s => ({ titre: `Séance ${s}`, date })) }))
            });
            showNotification('Formation créée', 'success');
        }
        window.closeModal();
        renderFormations();
    };

    window.openDeleteModal = function (id) {
        formationToDelete = id;
        document.getElementById('deleteModal').classList.add('show');
        if (window.lucide) lucide.createIcons();
    };

    window.closeDeleteModal = function () {
        formationToDelete = null;
        document.getElementById('deleteModal').classList.remove('show');
    };

    window.confirmDelete = function () {
        formations = formations.filter(f => f.id !== formationToDelete);
        window.closeDeleteModal();
        renderFormations();
        showNotification('Formation supprimée', 'success');
    };
}

function renderFormations() {
    const list = document.getElementById('formationsList');
    if (!list) return;

    const searchInput = document.getElementById('searchInput');
    const statusFilter = document.getElementById('statusFilter');

    const search = searchInput ? searchInput.value.toLowerCase() : '';
    const status = statusFilter ? statusFilter.value : 'all';

    const filtered = formations.filter(f => (f.nom.toLowerCase().includes(search) || f.description.toLowerCase().includes(search)) && (status === 'all' || f.statut === status));

    const countEl = document.getElementById('formationCount');
    if (countEl) countEl.textContent = formations.length;

    list.innerHTML = filtered.map(f => `
        <div class="card formation-card ${expandedFormation === f.id ? 'expanded' : ''}" style="padding:0;overflow:hidden;margin-bottom:16px;">
            <div style="padding:20px;cursor:pointer;" onclick="toggleExpand(${f.id})">
                <div class="flex items-center gap-md">
                    <button class="btn btn-icon btn-outline btn-sm expand-btn ${expandedFormation === f.id ? 'expanded' : ''}">
                        <i data-lucide="chevron-down" style="width:18px;height:18px;"></i>
                    </button>
                    <div class="stat-card-icon primary" style="width:48px;height:48px;">
                        <i data-lucide="book-open" style="width:24px;height:24px;"></i>
                    </div>
                    <div style="flex:1;min-width:0;">
                        <div class="flex items-center justify-between gap-md">
                            <div>
                                <h3 style="font-size:1.125rem;font-weight:600;color:var(--gray-900);">${f.nom}</h3>
                                <p style="font-size:0.875rem;color:var(--gray-500);margin-top:4px;">${f.description}</p>
                                <div class="flex items-center gap-md" style="margin-top:8px;">
                                    <span class="badge badge-gray"><i data-lucide="calendar" style="width:12px;height:12px;"></i> ${formatDate(f.dateCreation)}</span>
                                    <span class="badge badge-primary"><i data-lucide="layers" style="width:12px;height:12px;"></i> ${f.niveaux.length} niveaux</span>
                                    <span class="badge badge-accent"><i data-lucide="clock" style="width:12px;height:12px;"></i> ${f.niveaux.length * 6} séances</span>
                                </div>
                            </div>
                            <div class="flex items-center gap-sm">
                                <span class="badge ${f.statut === 'actif' ? 'badge-accent' : 'badge-gray'}">${f.statut === 'actif' ? 'Actif' : 'Inactif'}</span>
                                <button onclick="event.stopPropagation();openEditModal(${f.id})" class="btn btn-icon btn-outline btn-sm" style="color:var(--secondary-600);">
                                    <i data-lucide="pencil" style="width:16px;height:16px;"></i>
                                </button>
                                <button onclick="event.stopPropagation();openDeleteModal(${f.id})" class="btn btn-icon btn-outline btn-sm" style="color:var(--danger-main);">
                                    <i data-lucide="trash-2" style="width:16px;height:16px;"></i>
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            <div class="expand-section ${expandedFormation === f.id ? 'expanded' : ''}" style="background:var(--gray-50);border-top:1px solid var(--gray-100);">
                <div style="padding:24px;">
                    ${f.niveaux.map((n, i) => `
                        <div class="card" style="margin-bottom:16px;padding:16px;">
                            <div class="flex items-center gap-md" style="margin-bottom:16px;">
                                <div class="level-badge" style="background:${levelColors[i]}">${i + 1}</div>
                                <div>
                                    <h4 style="font-weight:600;color:var(--gray-800);">${n.nom}</h4>
                                    <p style="font-size:0.75rem;color:var(--gray-500);">${n.seances.length} séances</p>
                                </div>
                            </div>
                            <div class="grid grid-cols-3 gap-sm">
                                ${n.seances.map((s, si) => `
                                    <div class="seance-card" style="background:var(--gray-50);padding:12px;border-radius:8px;border:1px solid var(--gray-100);">
                                        <div class="flex items-center gap-sm">
                                            <div style="width:28px;height:28px;border-radius:6px;background:white;border:1px solid var(--gray-200);display:flex;align-items:center;justify-content:center;font-size:0.75rem;font-weight:600;color:var(--primary-900);">${si + 1}</div>
                                            <div style="flex:1;min-width:0;">
                                                <div style="font-size:0.875rem;font-weight:500;color:var(--gray-700);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">${s.titre}</div>
                                                <div style="font-size:0.75rem;color:var(--gray-400);">${formatDate(s.date)}</div>
                                            </div>
                                        </div>
                                    </div>
                                `).join('')}
                            </div>
                        </div>
                    `).join('')}
                </div>
            </div>
        </div>
    `).join('');

    if (window.lucide) lucide.createIcons();
}


/* ==========================================
   Affectations Logic
   ========================================== */
const formateurs = {
    1: { nom: "Jean Martin", role: "Expert Web", avatar: "Jean+Martin", color: "1E3A8A" },
    2: { nom: "Sophie Leroy", role: "Data Scientist", avatar: "Sophie+Leroy", color: "FBBF24" },
    3: { nom: "Pierre Dubois", role: "Coach Leadership", avatar: "Pierre+Dubois", color: "10B981" },
    4: { nom: "Claire Bernard", role: "UX Designer", avatar: "Claire+Bernard", color: "8B5CF6" },
    5: { nom: "Marc Petit", role: "Marketing Specialist", avatar: "Marc+Petit", color: "EC4899" },
    6: { nom: "Emma Durand", role: "Full Stack Developer", avatar: "Emma+Durand", color: "F59E0B" }
};

const formationsMapping = {
    "dev-web": "Développement Web Full Stack",
    "data-science": "Data Science & ML",
    "leadership": "Leadership et Management",
    "ux-ui": "Design UX/UI",
    "marketing": "Marketing Digital"
};

let affectations = [
    { id: 1, formateurId: 1, formation: "dev-web", niveaux: [1, 2, 3, 4], date: "2026-02-06", statut: "actif" },
    { id: 2, formateurId: 2, formation: "data-science", niveaux: [1, 2], date: "2026-02-05", statut: "actif" },
    { id: 3, formateurId: 3, formation: "leadership", niveaux: [1], date: "2026-02-03", statut: "en-attente" },
    { id: 4, formateurId: 4, formation: "ux-ui", niveaux: [1, 2, 3], date: "2026-02-01", statut: "termine" },
    { id: 5, formateurId: 5, formation: "marketing", niveaux: [1, 2, 3, 4], date: "2026-01-28", statut: "actif" },
    { id: 6, formateurId: 6, formation: "dev-web", niveaux: [3, 4], date: "2026-01-25", statut: "termine" },
    { id: 7, formateurId: 2, formation: "leadership", niveaux: [2, 3], date: "2026-01-20", statut: "termine" },
    { id: 8, formateurId: 1, formation: "marketing", niveaux: [1, 2], date: "2026-01-15", statut: "en-attente" }
];

let affectationToDelete = null;
let affectationsSortField = null;
let affectationsSortAsc = true;

function initAffectations() {
    console.log('Initializing Affectations');
    renderAffectations();

    // Globals needed for onclicks
    window.getStatusBadge = function (s) {
        const map = {
            'actif': ['badge-accent', 'Actif'],
            'en-attente': ['badge-secondary', 'En attente'],
            'termine': ['badge-gray', 'Terminé']
        };
        const cls = map[s] ? map[s][0] : 'badge-gray';
        const label = map[s] ? map[s][1] : s;
        return `<span class="badge ${cls}"><span class="badge-dot"></span>${label}</span>`;
    };

    window.updateStatsAffectations = function () { // Renamed slightly to avoid clash
        document.getElementById('totalAffectations').textContent = affectations.length;
        const countEl = document.getElementById('affectationCount');
        if (countEl) countEl.textContent = affectations.length;

        const unique = [...new Set(affectations.filter(a => a.statut === 'actif').map(a => a.formateurId))];
        document.getElementById('activeFormateurs').textContent = unique.length;
        document.getElementById('pendingCount').textContent = affectations.filter(a => a.statut === 'en-attente').length;
        document.getElementById('completedCount').textContent = affectations.filter(a => a.statut === 'termine').length;
    };

    window.sortBy = function (field) {
        if (affectationsSortField === field) affectationsSortAsc = !affectationsSortAsc;
        else { affectationsSortField = field; affectationsSortAsc = true; }
        renderAffectations();
    };

    window.filterAffectations = function () { renderAffectations(); };

    window.openAddModal = function () {
        if (!document.getElementById('affectationModal')) return;
        document.getElementById('modalTitle').textContent = 'Nouvelle Affectation';
        document.getElementById('affectationId').value = '';
        document.getElementById('formateurSelect').value = '';
        document.getElementById('formationSelect').value = '';
        document.querySelectorAll('input[name="niveau"]').forEach(cb => cb.checked = false);
        document.getElementById('dateAffectation').value = new Date().toISOString().split('T')[0];
        document.getElementById('statusSelect').value = 'actif';
        document.getElementById('affectationModal').classList.add('show');
        if (window.lucide) lucide.createIcons();
    };

    window.openEditModal = function (id) {
        const a = affectations.find(x => x.id === id);
        if (!a) return;
        document.getElementById('modalTitle').textContent = 'Modifier l\'Affectation';
        document.getElementById('affectationId').value = id;
        document.getElementById('formateurSelect').value = a.formateurId;
        document.getElementById('formationSelect').value = a.formation;
        document.querySelectorAll('input[name="niveau"]').forEach(cb => cb.checked = a.niveaux.includes(parseInt(cb.value)));
        document.getElementById('dateAffectation').value = a.date;
        document.getElementById('statusSelect').value = a.statut;
        document.getElementById('affectationModal').classList.add('show');
        if (window.lucide) lucide.createIcons();
    };

    window.closeModal = function () {
        const modal = document.getElementById('affectationModal');
        if (modal) modal.classList.remove('show');
    };

    window.saveAffectation = function () {
        const id = document.getElementById('affectationId').value;
        const formateurId = parseInt(document.getElementById('formateurSelect').value);
        const formation = document.getElementById('formationSelect').value;
        const niveaux = [...document.querySelectorAll('input[name="niveau"]:checked')].map(cb => parseInt(cb.value));
        const date = document.getElementById('dateAffectation').value;
        const statut = document.getElementById('statusSelect').value;

        if (!formateurId || !formation || niveaux.length === 0) {
            showNotification('Veuillez remplir tous les champs', 'error');
            return;
        }

        if (id) {
            const a = affectations.find(x => x.id === parseInt(id));
            if (a) {
                a.formateurId = formateurId; a.formation = formation; a.niveaux = niveaux; a.date = date; a.statut = statut;
                showNotification('Affectation modifiée', 'success');
            }
        } else {
            affectations.unshift({ id: Date.now(), formateurId, formation, niveaux, date, statut });
            showNotification('Affectation créée', 'success');
        }
        window.closeModal();
        renderAffectations();
    };

    window.openDeleteModal = function (id) {
        affectationToDelete = id;
        document.getElementById('deleteModal').classList.add('show');
        if (window.lucide) lucide.createIcons();
    };

    window.closeDeleteModal = function () {
        affectationToDelete = null;
        document.getElementById('deleteModal').classList.remove('show');
    };

    window.confirmDelete = function () {
        affectations = affectations.filter(a => a.id !== affectationToDelete);
        window.closeDeleteModal();
        renderAffectations();
        showNotification('Affectation supprimée', 'success');
    };

    window.showDetail = function (id) {
        const a = affectations.find(x => x.id === id);
        if (!a) return;
        const f = formateurs[a.formateurId];
        document.getElementById('detailContent').innerHTML = `
            <div class="flex items-center gap-lg" style="margin-bottom:24px;padding-bottom:24px;border-bottom:1px solid var(--gray-100);">
                <img src="https://ui-avatars.com/api/?name=${f.avatar}&background=${f.color}&color=fff&size=96" style="width:80px;height:80px;border-radius:50%;">
                <div>
                    <h3 style="font-size:1.25rem;font-weight:600;color:var(--gray-900);">${f.nom}</h3>
                    <p style="color:var(--gray-500);">${f.role}</p>
                    ${window.getStatusBadge(a.statut)}
                </div>
            </div>
            <div class="grid grid-cols-2 gap-lg">
                <div class="card" style="margin:0;">
                    <div style="font-size:0.875rem;color:var(--gray-500);margin-bottom:8px;">Formation</div>
                    <div style="font-weight:600;color:var(--gray-900);">${formationsMapping[a.formation]}</div>
                </div>
                <div class="card" style="margin:0;">
                    <div style="font-size:0.875rem;color:var(--gray-500);margin-bottom:8px;">Date d'affectation</div>
                    <div style="font-weight:600;color:var(--gray-900);">${formatDate(a.date)}</div>
                </div>
            </div>
            <div style="margin-top:24px;">
                <div style="font-size:0.875rem;color:var(--gray-500);margin-bottom:12px;">Niveaux assignés</div>
                <div class="flex gap-md">
                    ${[1, 2, 3, 4].map(n => `
                        <div class="card" style="margin:0;flex:1;text-align:center;${a.niveaux.includes(n) ? 'border-color:var(--primary-500);background:var(--primary-50);' : 'opacity:0.5;'}">
                            <div style="font-size:1.5rem;font-weight:700;color:${a.niveaux.includes(n) ? 'var(--primary-900)' : 'var(--gray-400)'};">N${n}</div>
                            <div style="font-size:0.75rem;color:var(--gray-500);">Niveau ${n}</div>
                        </div>
                    `).join('')}
                </div>
            </div>
        `;
        document.getElementById('detailModal').classList.add('show');
        if (window.lucide) lucide.createIcons();
    };

    window.closeDetailModal = function () {
        document.getElementById('detailModal').classList.remove('show');
    };
}

function renderAffectations() {
    const list = document.getElementById('affectationsTableBody');
    if (!list) return;

    const searchInput = document.getElementById('searchInput');
    const formationFilter = document.getElementById('formationFilter');
    const statusFilter = document.getElementById('statusFilter');

    const search = searchInput ? searchInput.value.toLowerCase() : '';
    const formation = formationFilter ? formationFilter.value : 'all';
    const status = statusFilter ? statusFilter.value : 'all';

    let filtered = affectations.filter(a => {
        const f = formateurs[a.formateurId];
        const matchSearch = f.nom.toLowerCase().includes(search) || formationsMapping[a.formation].toLowerCase().includes(search);
        const matchFormation = formation === 'all' || a.formation === formation;
        const matchStatus = status === 'all' || a.statut === status;
        return matchSearch && matchFormation && matchStatus;
    });

    if (affectationsSortField) {
        filtered.sort((a, b) => {
            let va, vb;
            if (affectationsSortField === 'formateur') { va = formateurs[a.formateurId].nom; vb = formateurs[b.formateurId].nom; }
            else if (affectationsSortField === 'formation') { va = formationsMapping[a.formation]; vb = formationsMapping[b.formation]; }
            else if (affectationsSortField === 'date') { va = a.date; vb = b.date; }
            if (va < vb) return affectationsSortAsc ? -1 : 1;
            if (va > vb) return affectationsSortAsc ? 1 : -1;
            return 0;
        });
    }

    list.innerHTML = filtered.map(a => {
        const f = formateurs[a.formateurId];
        return `
            <tr class="affectation-row clickable" onclick="showDetail(${a.id})">
                <td><i data-lucide="grip-vertical" class="drag-handle" style="width:18px;height:18px;"></i></td>
                <td>
                    <div class="flex items-center gap-md">
                        <img src="https://ui-avatars.com/api/?name=${f.avatar}&background=${f.color}&color=fff" style="width:40px;height:40px;border-radius:50%;">
                        <div>
                            <div style="font-weight:500;color:var(--gray-900);">${f.nom}</div>
                            <div style="font-size:0.875rem;color:var(--gray-500);">${f.role}</div>
                        </div>
                    </div>
                </td>
                <td>
                    <div style="color:var(--gray-900);">${formationsMapping[a.formation]}</div>
                </td>
                <td>
                    <div class="flex gap-sm">
                        ${a.niveaux.map(n => `<span class="badge badge-primary" style="padding:4px 8px;">N${n}</span>`).join('')}
                    </div>
                </td>
                <td>${formatDate(a.date)}</td>
                <td>${window.getStatusBadge(a.statut)}</td>
                <td class="text-right">
                    <div class="flex gap-sm" style="justify-content:flex-end;" onclick="event.stopPropagation();">
                        <button onclick="showDetail(${a.id})" class="btn btn-icon btn-outline btn-sm">
                            <i data-lucide="eye" style="width:16px;height:16px;"></i>
                        </button>
                        <button onclick="openEditModal(${a.id})" class="btn btn-icon btn-outline btn-sm" style="color:var(--secondary-600);">
                            <i data-lucide="pencil" style="width:16px;height:16px;"></i>
                        </button>
                        <button onclick="openDeleteModal(${a.id})" class="btn btn-icon btn-outline btn-sm" style="color:var(--danger-main);">
                            <i data-lucide="trash-2" style="width:16px;height:16px;"></i>
                        </button>
                    </div>
                </td>
            </tr>
        `;
    }).join('');

    if (window.lucide) lucide.createIcons();
    window.updateStatsAffectations();
}


/* ==========================================
   Suivi Logic
   ========================================== */
const students = [
    { id: 1, nom: "MARTIN", prenom: "Lucas", formation: "dev-web", niveau: 3, seancesTotal: 24, seancesValidees: 20, seancesAbsent: 2, formateur: "jean-martin", eligible: true },
    { id: 2, nom: "BERNARD", prenom: "Emma", formation: "dev-web", niveau: 4, seancesTotal: 24, seancesValidees: 24, seancesAbsent: 0, formateur: "jean-martin", eligible: true },
    { id: 3, nom: "DUBOIS", prenom: "Nathan", formation: "data-science", niveau: 2, seancesTotal: 24, seancesValidees: 12, seancesAbsent: 4, formateur: "sophie-leroy", eligible: false },
    { id: 4, nom: "THOMAS", prenom: "Chloé", formation: "data-science", niveau: 3, seancesTotal: 24, seancesValidees: 18, seancesAbsent: 1, formateur: "sophie-leroy", eligible: true },
    { id: 5, nom: "ROBERT", prenom: "Hugo", formation: "leadership", niveau: 1, seancesTotal: 24, seancesValidees: 4, seancesAbsent: 1, formateur: "pierre-dubois", eligible: false },
    { id: 6, nom: "RICHARD", prenom: "Léa", formation: "leadership", niveau: 2, seancesTotal: 24, seancesValidees: 10, seancesAbsent: 0, formateur: "pierre-dubois", eligible: false },
    { id: 7, nom: "PETIT", prenom: "Louis", formation: "ux-ui", niveau: 4, seancesTotal: 24, seancesValidees: 22, seancesAbsent: 1, formateur: "claire-bernard", eligible: true },
    { id: 8, nom: "DURAND", prenom: "Manon", formation: "ux-ui", niveau: 3, seancesTotal: 24, seancesValidees: 16, seancesAbsent: 2, formateur: "claire-bernard", eligible: false },
    { id: 9, nom: "LEROY", prenom: "Théo", formation: "marketing", niveau: 2, seancesTotal: 24, seancesValidees: 11, seancesAbsent: 1, formateur: "jean-martin", eligible: false },
    { id: 10, nom: "MOREAU", prenom: "Camille", formation: "marketing", niveau: 4, seancesTotal: 24, seancesValidees: 23, seancesAbsent: 0, formateur: "jean-martin", eligible: true },
    { id: 11, nom: "SIMON", prenom: "Raphaël", formation: "dev-web", niveau: 2, seancesTotal: 24, seancesValidees: 9, seancesAbsent: 3, formateur: "jean-martin", eligible: false },
    { id: 12, nom: "LAURENT", prenom: "Inès", formation: "data-science", niveau: 4, seancesTotal: 24, seancesValidees: 24, seancesAbsent: 0, formateur: "sophie-leroy", eligible: true }
];

let filteredStudents = [...students];
let suiviSortField = null;
let suiviSortAsc = true;

function initSuivi() {
    console.log('Initializing Suivi');
    renderStudents();
    updateStatsSuivi(); // Renamed slightly

    // Globals
    window.getStatusInfo = function (validees, total) {
        const pct = (validees / total) * 100;
        if (pct === 100) return { label: 'Validé', cls: 'badge-accent' };
        if (pct >= 50) return { label: 'En cours', cls: 'badge-secondary' };
        return { label: 'À compléter', cls: 'badge-danger' };
    };

    window.getFormationStatus = function (niveau, validees, total) {
        if (niveau === 4 && validees === total) return { label: 'Certifié', cls: 'badge-accent' };
        if (niveau >= 3 && validees >= total * 0.8) return { label: 'Éligible', cls: 'badge-primary' };
        return { label: 'En cours', cls: 'badge-secondary' };
    };

    window.filterStudents = function () {
        const search = document.getElementById('searchStudent').value.toLowerCase();
        const formation = document.getElementById('formationFilter').value;
        const niveau = document.getElementById('niveauFilter').value;
        const formateur = document.getElementById('formateurFilter').value;
        const certOnly = document.getElementById('certificationFilter').checked;

        filteredStudents = students.filter(s => {
            const matchSearch = s.nom.toLowerCase().includes(search) || s.prenom.toLowerCase().includes(search);
            const matchFormation = formation === 'all' || s.formation === formation;
            const matchNiveau = niveau === 'all' || s.niveau === parseInt(niveau);
            const matchFormateur = formateur === 'all' || s.formateur === formateur;
            const matchCert = !certOnly || s.eligible;
            return matchSearch && matchFormation && matchNiveau && matchFormateur && matchCert;
        });

        renderStudents();
        updateStatsSuivi();
    };

    window.updateStatsSuivi = function () { // Renamed slightly
        document.getElementById('totalStudents').textContent = students.length;
        document.getElementById('inProgressCount').textContent = students.filter(s => s.niveau < 4 || s.seancesValidees < s.seancesTotal).length;
        document.getElementById('certifiedCount').textContent = students.filter(s => s.niveau === 4 && s.seancesValidees === s.seancesTotal).length;
        document.getElementById('eligibleCount').textContent = students.filter(s => s.eligible).length;
    };

    window.exportData = function (format) {
        showNotification(`Export ${format.toUpperCase()} en cours...`, 'info');
        setTimeout(() => showNotification(`Fichier ${format.toUpperCase()} téléchargé`, 'success'), 1500);
    };

    window.showDetails = function (id) {
        const s = students.find(x => x.id === id);
        if (!s) return;

        const enCours = s.seancesTotal - s.seancesValidees - s.seancesAbsent;
        const pct = Math.round((s.seancesValidees / s.seancesTotal) * 100);
        const nStatus = window.getStatusInfo(s.seancesValidees, s.seancesTotal);
        const fStatus = window.getFormationStatus(s.niveau, s.seancesValidees, s.seancesTotal);

        document.getElementById('modalAvatar').src = `https://ui-avatars.com/api/?name=${s.prenom}+${s.nom}&background=1E3A8A&color=fff&size=112`;
        document.getElementById('modalName').textContent = `${s.prenom} ${s.nom}`;
        document.getElementById('modalFormation').textContent = formationsMapping[s.formation];

        document.getElementById('modalContent').innerHTML = `
            <div class="grid grid-cols-2 gap-md" style="margin-bottom:24px;">
                <div class="card" style="margin:0;background:var(--primary-50);">
                    <div style="font-size:0.75rem;color:var(--primary-600);margin-bottom:4px;">Niveau Actuel</div>
                    <div style="font-size:1.5rem;font-weight:700;color:var(--primary-900);">Niveau ${s.niveau}</div>
                </div>
                <div class="card" style="margin:0;background:var(--accent-50);">
                    <div style="font-size:0.75rem;color:var(--accent-600);margin-bottom:4px;">Progression</div>
                    <div style="font-size:1.5rem;font-weight:700;color:var(--accent-700);">${pct}%</div>
                </div>
            </div>

            <div class="card" style="margin:0 0 24px 0;background:var(--gray-50);">
                <h4 style="font-weight:600;margin-bottom:16px;">Séances</h4>
                <div style="margin-bottom:16px;">
                    <div class="flex items-center justify-between" style="margin-bottom:8px;">
                        <div class="flex items-center gap-sm"><span style="width:12px;height:12px;border-radius:50%;background:var(--accent-500);"></span><span>Validées</span></div>
                        <strong>${s.seancesValidees}</strong>
                    </div>
                    <div class="flex items-center justify-between" style="margin-bottom:8px;">
                        <div class="flex items-center gap-sm"><span style="width:12px;height:12px;border-radius:50%;background:var(--secondary-400);"></span><span>En cours</span></div>
                        <strong>${enCours}</strong>
                    </div>
                    <div class="flex items-center justify-between">
                        <div class="flex items-center gap-sm"><span style="width:12px;height:12px;border-radius:50%;background:var(--danger-main);"></span><span>Absences</span></div>
                        <strong>${s.seancesAbsent}</strong>
                    </div>
                </div>
                <div class="progress" style="height:10px;">
                    <div class="progress-bar progress-bar-accent" style="width:${(s.seancesValidees / s.seancesTotal) * 100}%;"></div>
                    <div class="progress-bar progress-bar-secondary" style="width:${(enCours / s.seancesTotal) * 100}%;"></div>
                    <div class="progress-bar progress-bar-danger" style="width:${(s.seancesAbsent / s.seancesTotal) * 100}%;"></div>
                </div>
            </div>

            <div class="grid grid-cols-2 gap-md">
                <div class="card ${nStatus.cls}" style="margin:0;text-align:center;">
                    <div style="font-size:0.75rem;opacity:0.75;">Statut Niveau</div>
                    <div style="font-weight:600;">${nStatus.label}</div>
                </div>
                <div class="card ${fStatus.cls}" style="margin:0;text-align:center;">
                    <div style="font-size:0.75rem;opacity:0.75;">Statut Formation</div>
                    <div style="font-weight:600;">${fStatus.label}</div>
                </div>
            </div>

            ${s.eligible ? `
            <div class="card" style="margin:24px 0 0 0;background:var(--primary-50);border:1px solid var(--primary-200);">
                <div class="flex items-center gap-md">
                    <div style="width:44px;height:44px;border-radius:50%;background:var(--primary-100);display:flex;align-items:center;justify-content:center;">
                        <i data-lucide="award" style="width:22px;height:22px;color:var(--primary-700);"></i>
                    </div>
                    <div>
                        <div style="font-weight:600;color:var(--primary-800);">Éligible à la certification</div>
                        <div style="font-size:0.875rem;color:var(--primary-600);">Peut passer l'examen</div>
                    </div>
                </div>
            </div>
            ` : ''}
        `;
        document.getElementById('detailModal').classList.add('show');
        if (window.lucide) lucide.createIcons();
    };

    window.closeDetailModal = function () {
        document.getElementById('detailModal').classList.remove('show');
    };

    // Initialize Charts if on page
    if (document.getElementById('formationChart')) {
        new Chart(document.getElementById('formationChart'), {
            type: 'bar',
            data: {
                labels: ['Dev Web', 'Data Science', 'Leadership', 'UX/UI', 'Marketing'],
                datasets: [{ data: [3, 3, 2, 2, 2], backgroundColor: ['rgba(30,58,138,0.9)', 'rgba(16,185,129,0.9)', 'rgba(251,191,36,0.9)', 'rgba(139,92,246,0.9)', 'rgba(236,72,153,0.9)'], borderRadius: 8, borderSkipped: false }]
            },
            options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true, grid: { color: 'rgba(0,0,0,0.05)' } }, x: { grid: { display: false } } } }
        });
    }

    if (document.getElementById('progressionChart')) {
        new Chart(document.getElementById('progressionChart'), {
            type: 'line',
            data: {
                labels: ['Niveau 1', 'Niveau 2', 'Niveau 3', 'Niveau 4'],
                datasets: [{ data: [85, 78, 72, 95], borderColor: '#10B981', backgroundColor: 'rgba(16,185,129,0.1)', tension: 0.4, fill: true, pointBackgroundColor: '#10B981', pointBorderColor: '#fff', pointBorderWidth: 2, pointRadius: 6 }]
            },
            options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true, max: 100, grid: { color: 'rgba(0,0,0,0.05)' }, ticks: { callback: v => v + '%' } }, x: { grid: { display: false } } } }
        });
    }
}

function renderStudents() {
    let data = [...filteredStudents];
    if (suiviSortField) {
        data.sort((a, b) => {
            let va = suiviSortField === 'nom' ? a.nom : formationsMapping[a.formation];
            let vb = suiviSortField === 'nom' ? b.nom : formationsMapping[b.formation];
            if (va < vb) return suiviSortAsc ? -1 : 1;
            if (va > vb) return suiviSortAsc ? 1 : -1;
            return 0;
        });
    }

    const showingEl = document.getElementById('showingCount');
    if (showingEl) showingEl.textContent = `${data.length} élèves`;

    const list = document.getElementById('studentsTableBody');
    if (!list) return;

    list.innerHTML = data.map(s => {
        const enCours = s.seancesTotal - s.seancesValidees - s.seancesAbsent;
        const nStatus = window.getStatusInfo(s.seancesValidees, s.seancesTotal);
        const fStatus = window.getFormationStatus(s.niveau, s.seancesValidees, s.seancesTotal);
        const pct = Math.round((s.seancesValidees / s.seancesTotal) * 100);

        return `
            <tr class="clickable" onclick="showDetails(${s.id})">
                <td>
                    <div class="flex items-center gap-md">
                        <img src="https://ui-avatars.com/api/?name=${s.prenom}+${s.nom}&background=1E3A8A&color=fff" style="width:40px;height:40px;border-radius:50%;">
                        <div>
                            <div style="font-weight:500;color:var(--gray-900);">${s.nom} ${s.prenom}</div>
                            ${s.eligible ? '<span class="badge badge-accent" style="font-size:0.65rem;padding:2px 6px;">Éligible</span>' : ''}
                        </div>
                    </div>
                </td>
                <td>${formationsMapping[s.formation]}</td>
                <td><span class="badge badge-primary">Niveau ${s.niveau}</span></td>
                <td>
                    <div style="width:120px;">
                        <div class="flex items-center justify-between" style="font-size:0.75rem;margin-bottom:4px;">
                            <span style="color:var(--gray-500);">${s.seancesValidees}/${s.seancesTotal}</span>
                            <span style="font-weight:500;">${pct}%</span>
                        </div>
                        <div class="progress" style="height:6px;">
                            <div class="progress-bar progress-bar-accent" style="width:${(s.seancesValidees / s.seancesTotal) * 100}%;"></div>
                            <div class="progress-bar progress-bar-secondary" style="width:${(enCours / s.seancesTotal) * 100}%;"></div>
                            <div class="progress-bar progress-bar-danger" style="width:${(s.seancesAbsent / s.seancesTotal) * 100}%;"></div>
                        </div>
                        <div class="flex gap-md" style="font-size:0.7rem;margin-top:4px;">
                            <span style="color:var(--accent-600);">✓${s.seancesValidees}</span>
                            <span style="color:var(--secondary-600);">◷${enCours}</span>
                            <span style="color:#ef4444;">✗${s.seancesAbsent}</span>
                        </div>
                    </div>
                </td>
                <td><span class="badge ${nStatus.cls}">${nStatus.label}</span></td>
                <td><span class="badge ${fStatus.cls}">${fStatus.label}</span></td>
                <td class="text-right">
                    <button onclick="event.stopPropagation();showDetails(${s.id})" class="btn btn-icon btn-outline btn-sm">
                        <i data-lucide="eye" style="width:16px;height:16px;"></i>
                    </button>
                </td>
            </tr>
        `;
    }).join('');

    if (window.lucide) lucide.createIcons();
}

window.updateStatsSuivi = function () { // Renamed slightly
    document.getElementById('totalStudents').textContent = students.length;
    document.getElementById('inProgressCount').textContent = students.filter(s => s.niveau < 4 || s.seancesValidees < s.seancesTotal).length;
    document.getElementById('certifiedCount').textContent = students.filter(s => s.niveau === 4 && s.seancesValidees === s.seancesTotal).length;
    document.getElementById('eligibleCount').textContent = students.filter(s => s.eligible).length;
};


// Sort function for students needs to be global
window.sortByStudent = function (field) {
    if (suiviSortField === field) suiviSortAsc = !suiviSortAsc;
    else { suiviSortField = field; suiviSortAsc = true; }
    renderStudents();
};
