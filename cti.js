/* ═══════════════════════════════════════
   CTI — Computer Telephony Integration
   نظام ربط سنترال الهاتف
═══════════════════════════════════════ */

const patients = [
  { name:'أحمد محمد سعيد', phone:'01012345678', note:'مريض نشط | تقويم — جلسة 4/6', visits:14, debt:1200, rating:'4.2', avatar:'أح' },
  { name:'نهال إبراهيم',    phone:'01098765432', note:'مريضة نشطة | حشو مكتمل',          visits:6,  debt:0,    rating:'3.8', avatar:'نه' },
  { name:'محمود خالد',      phone:'01155556666', note:'قيد العلاج | زراعة × 3 — جلسة 2/8', visits:8, debt:8500, rating:'4.0', avatar:'مح' },
  { name:'رقم غير معروف',   phone:'01055554444', note:'لا يوجد في قاعدة البيانات',          visits:0,  debt:0,    rating:'—',   avatar:'؟'  }
];
let ptIndex = 0;
let callTimer = null;
let callSeconds = 0;
let isMuted = false;

// CSS animations
const style = document.createElement('style');
style.textContent = `
@keyframes cti-ring { 0%{transform:scale(1)} 100%{transform:scale(1.02)} }
@keyframes pulse { 0%{opacity:1;transform:scale(1)} 50%{opacity:.6;transform:scale(1.3)} 100%{opacity:1;transform:scale(1)} }
@keyframes toast-in { from{opacity:0;transform:translateY(20px)} to{opacity:1;transform:translateY(0)} }
@keyframes toast-out { from{opacity:1;transform:translateY(0)} to{opacity:0;transform:translateY(-10px)} }
.notif-it:hover { background:rgba(0,0,0,.04) !important; }
.ntab { transition: all .2s; }
.ntab:hover { color: var(--ac2) !important; }
.active-ntab { color: var(--ac2) !important; border-bottom-color: var(--ac2) !important; }
`;
document.head.appendChild(style);

// Update notification bell
function updateNotifBell() {
  const btn = document.querySelector('.nb');
  if (btn) {
    btn.onclick = function() { openNotifPanel(); };
  }
}

function triggerIncomingCall(name, phone, note) {
  const pt = patients[ptIndex % patients.length];
  ptIndex++;
  const n = name || pt.name;
  const p = phone || pt.phone;
  const no = note || pt.note;
  document.getElementById('cti-name').textContent = n;
  document.getElementById('cti-phone').textContent = p;
  document.getElementById('cti-note').textContent = no;
  document.getElementById('cti-avatar').textContent = n.substring(0,2);
  document.getElementById('cti-incoming').style.display = 'block';
  document.getElementById('cti-active').style.display = 'none';
  document.getElementById('cti-panel').style.display = 'block';
  // Play simulated ring sound via visual effect
  showToast('info', '📞 مكالمة واردة', n + ' — ' + p, false);
}

function showCTI(name, phone, note) {
  triggerIncomingCall(name, phone, note);
}

function answerCall() {
  const name = document.getElementById('cti-name').textContent;
  document.getElementById('cti-incoming').style.display = 'none';
  document.getElementById('cti-active').style.display = 'block';
  document.getElementById('cti-active-name').textContent = name;
  callSeconds = 0;
  callTimer = setInterval(() => {
    callSeconds++;
    const m = String(Math.floor(callSeconds/60)).padStart(2,'0');
    const s = String(callSeconds%60).padStart(2,'0');
    const el = document.getElementById('cti-timer');
    if(el) el.textContent = m + ':' + s;
  }, 1000);
  showToast('success', '📞 تم الرد', 'المكالمة نشطة مع ' + name);
}

function rejectCall() {
  const name = document.getElementById('cti-name').textContent;
  closeCTI();
  showToast('warning', '📞 تم الرفض', 'مكالمة ' + name + ' مرفوضة — ستُحفظ كـ فائتة');
}

function endCall() {
  clearInterval(callTimer);
  const name = document.getElementById('cti-active-name').textContent;
  const dur = document.getElementById('cti-timer').textContent;
  closeCTI();
  showToast('success', '📞 انتهت المكالمة', name + ' | مدة: ' + dur);
}

function saveCall() {
  endCall();
}

function closeCTI() {
  document.getElementById('cti-panel').style.display = 'none';
  clearInterval(callTimer);
}

function toggleMute() {
  isMuted = !isMuted;
  const btn = document.getElementById('cti-mute-btn');
  if (btn) {
    btn.textContent = isMuted ? '🔇 مكتوم' : '🔊 كتم';
    btn.style.background = isMuted ? 'rgba(231,76,60,.4)' : 'rgba(255,255,255,.15)';
  }
}

/* ═══════════════════════════════════════
   TOAST NOTIFICATION SYSTEM
   نظام التنبيهات الاحترافي
═══════════════════════════════════════ */

function showToast(type, title, message, autoDismiss = true) {
  const container = document.getElementById('toast-container');
  if (!container) return;
  const colors = {
    success: { bg:'#1e3a1e', border:'#27ae60', icon:'✅' },
    error:   { bg:'#3a1e1e', border:'#e74c3c', icon:'❌' },
    warning: { bg:'#3a2e1e', border:'#f39c12', icon:'⚠️' },
    info:    { bg:'#1e2e3a', border:'#3498db', icon:'ℹ️' }
  };
  const c = colors[type] || colors.info;
  const toast = document.createElement('div');
  toast.style.cssText = `background:${c.bg};border-right:4px solid ${c.border};border-radius:10px;padding:14px 16px;min-width:300px;max-width:360px;box-shadow:0 6px 24px rgba(0,0,0,.3);animation:toast-in .3s ease;pointer-events:all;display:flex;align-items:flex-start;gap:10px;direction:rtl`;
  toast.innerHTML = `
    <span style="font-size:18px;flex-shrink:0">${c.icon}</span>
    <div style="flex:1">
      <div style="font-weight:700;color:#fff;font-size:13px">${title}</div>
      ${message ? `<div style="font-size:12px;color:rgba(255,255,255,.7);margin-top:3px">${message}</div>` : ''}
    </div>
    <button onclick="this.parentElement.remove()" style="background:none;border:none;color:rgba(255,255,255,.5);font-size:16px;cursor:pointer;padding:0;line-height:1;flex-shrink:0">×</button>`;
  container.appendChild(toast);
  if (autoDismiss) {
    setTimeout(() => {
      toast.style.animation = 'toast-out .3s ease forwards';
      setTimeout(() => toast.remove(), 300);
    }, 4500);
  }
}

/* ═══════════════════════════════════════
   NOTIFICATION CENTER
═══════════════════════════════════════ */

function openNotifPanel() {
  document.getElementById('notif-panel').style.transform = 'translateX(0)';
  document.getElementById('notif-overlay').style.display = 'block';
}

function closeNotifPanel() {
  document.getElementById('notif-panel').style.transform = 'translateX(-100%)';
  document.getElementById('notif-overlay').style.display = 'none';
}

function markAllRead() {
  document.querySelectorAll('.notif-it.unread').forEach(el => {
    el.classList.remove('unread');
    el.style.background = 'transparent';
    el.style.opacity = '0.7';
    const dot = el.querySelector('div[style*="border-radius:50%"]');
    if (dot && dot.style.width === '8px') dot.remove();
  });
  document.querySelector('#notif-panel .active-ntab span').style.display = 'none';
  showToast('success', 'تم التحديث', 'كل الإشعارات مقروءة');
}

function filterNotif(type, el) {
  document.querySelectorAll('.ntab').forEach(t => {
    t.classList.remove('active-ntab');
    t.style.borderBottomColor = 'transparent';
    t.style.color = 'var(--txl)';
  });
  el.classList.add('active-ntab');
  el.style.borderBottomColor = 'var(--ac2)';
  el.style.color = 'var(--ac2)';
  document.querySelectorAll('.notif-it').forEach(item => {
    item.style.display = (type === 'all' || item.dataset.type === type) ? 'flex' : 'none';
  });
}

/* ═══ SIDEBAR - Add new items ═══ */
document.addEventListener('DOMContentLoaded', function() {
  updateNotifBell();

  // Inject new sidebar items
  const sb = document.querySelector('.sb .sb-sec:last-of-type');
  if(sb) {
    const items = [
      { id:'waiting', icon:'⏳', label:'قائمة الانتظار', badge:28 },
      { id:'recall',  icon:'📲', label:'حملات Recall', badge:null },
      { id:'report-inactive',   icon:'😴', label:'مرضى غير نشطين', badge:null },
      { id:'report-complaints', icon:'📊', label:'تقرير الشكاوى', badge:null }
    ];
    const sec = document.createElement('div');
    sec.className = 'sb-sec';
    sec.textContent = 'أدوات متقدمة';
    sec.style.marginTop = '8px';
    sb.parentElement.insertBefore(sec, sb.nextSibling);
    items.forEach((item, i) => {
      const mi = document.createElement('div');
      mi.className = 'mi';
      mi.innerHTML = `<span class="ic">${item.icon}</span> ${item.label}${item.badge ? ` <span class="mb">${item.badge}</span>` : ''}`;
      mi.onclick = function() { nav(item.id, this); };
      sec.parentElement.insertBefore(mi, sec.nextSibling.nextSibling ? sec.nextSibling : sec.nextSibling);
      // Insert after sec
      if(i === 0) sec.after(mi);
      else sec.parentElement.querySelectorAll('.mi.advanced-mi').length > 0
        ? sec.parentElement.appendChild(mi)
        : mi.classList.add('advanced-mi');
    });
    // Simpler: just append to sidebar
    const sbMenu = document.querySelector('.sb .sb-menu') || document.querySelector('.sb');
    items.forEach(item => {
      const exists = document.getElementById(item.id);
      if (!exists) return;
      // already handled
    });
  }

  // Welcome toast after 1.5s
  setTimeout(() => {
    showToast('info', '&#128276; تنبيه جديد', '3 شكاوى مفتوحة تجاوزت 48 ساعة');
  }, 1500);
  setTimeout(() => {
    showToast('warning', '🎯 Lead بحاجة متابعة', 'خالد عمر — 72 ساعة بدون رد');
  }, 3000);

  // Auto-trigger CTI demo after 6s
  setTimeout(() => {
    triggerIncomingCall();
  }, 6000);
});

/* ═══ nav() updated to handle new screens ═══ */
const _origNav = window.nav;
window.nav = function(id, el) {
  const extraTitles = {
    'waiting': 'قائمة الانتظار',
    'recall': 'حملات Recall',
    'report-inactive': 'المرضى غير النشطين',
    'report-complaints': 'تقرير الشكاوى'
  };
  if (extraTitles[id]) {
    document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
    document.querySelectorAll('.mi').forEach(m => m.classList.remove('active'));
    const screen = document.getElementById(id);
    if (screen) screen.classList.add('active');
    if (el) el.classList.add('active');
    document.getElementById('top-title').textContent = extraTitles[id];
    window.scrollTo(0, 0);
  } else if (_origNav) {
    _origNav(id, el);
  }
};
