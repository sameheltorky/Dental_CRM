// Navigation
function nav(id, el) {
  document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
  document.querySelectorAll('.mi').forEach(m => m.classList.remove('active'));
  document.getElementById(id).classList.add('active');
  if (el) el.classList.add('active');
  const titles = {
    'dash':'لوحة التحكم','leads':'العملاء المحتملون','patients':'المرضى',
    'pt-profile':'ملف المريض','appts':'جدول المواعيد','treats':'خطط العلاج',
    'treat-detail':'خطة العلاج','comms':'المكالمات والتواصل','tasks':'مهام المتابعة',
    'complaints':'الشكاوى','feedback':'التقييمات','reports':'التقارير','settings':'الإعدادات'
  };
  document.getElementById('top-title').textContent = titles[id] || '';
  window.scrollTo(0,0);
}

// Tabs
function switchTab(tabId, paneId, groupClass) {
  document.querySelectorAll('.' + groupClass + ' .tab').forEach(t => t.classList.remove('active'));
  document.querySelectorAll('.' + groupClass + ' .tp').forEach(p => p.classList.remove('active'));
  document.getElementById(tabId).classList.add('active');
  document.getElementById(paneId).classList.add('active');
}

// Dental Chart - tooth click
function toothClick(el, num) {
  const states = ['healthy','needs','inprogress','done'];
  const colors = {'healthy':'#e8f5e9','needs':'#ffebee','inprogress':'#fff8e1','done':'#e3f2fd'};
  const strokes = {'healthy':'#81c784','needs':'#e57373','inprogress':'#ffb74d','done':'#64b5f6'};
  const rect = el.querySelector('rect');
  let cur = el.dataset.state || 'healthy';
  let next = states[(states.indexOf(cur)+1) % states.length];
  el.dataset.state = next;
  rect.setAttribute('fill', colors[next]);
  rect.setAttribute('stroke', strokes[next]);
}

// Show patient profile
function showPatient(name, code, phone, status, branch) {
  document.getElementById('pt-name').textContent = name;
  document.getElementById('pt-code').textContent = code;
  document.getElementById('pt-phone').textContent = phone;
  document.getElementById('pt-status').textContent = status;
  document.getElementById('pt-branch').textContent = branch;
  nav('pt-profile', null);
  document.querySelectorAll('.mi').forEach(m => m.classList.remove('active'));
}

// Alert dismiss
document.addEventListener('click', function(e) {
  if (e.target.classList.contains('al-close')) {
    e.target.parentElement.remove();
  }
});

// Init
document.addEventListener('DOMContentLoaded', function() {
  // Animate stat numbers
  document.querySelectorAll('.sn h3[data-val]').forEach(el => {
    const target = parseInt(el.dataset.val);
    let cur = 0;
    const step = Math.ceil(target / 30);
    const t = setInterval(() => {
      cur = Math.min(cur + step, target);
      el.textContent = cur.toLocaleString('ar-EG');
      if (cur >= target) clearInterval(t);
    }, 30);
  });

  // Animate progress bars
  document.querySelectorAll('.pgb[data-w]').forEach(el => {
    setTimeout(() => el.style.width = el.dataset.w, 100);
  });

  // Bar chart animation
  document.querySelectorAll('.bf[data-h]').forEach(el => {
    setTimeout(() => el.style.height = el.dataset.h, 150);
  });
});
