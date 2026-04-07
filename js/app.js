// ===== College Management System - Core Application Logic =====

// ===== DEMO DATA INITIALIZATION =====
function initDemoData() {
  if (localStorage.getItem('cms_initialized')) return;

  const students = [
    { id: 'STU001', name: 'Aarav Sharma', email: 'aarav@college.edu', dept: 'Computer Science', year: 2, phone: '9876543210' },
    { id: 'STU002', name: 'Priya Patel', email: 'priya@college.edu', dept: 'Computer Science', year: 2, phone: '9876543211' },
    { id: 'STU003', name: 'Rohan Kumar', email: 'rohan@college.edu', dept: 'Electronics', year: 3, phone: '9876543212' },
    { id: 'STU004', name: 'Ananya Singh', email: 'ananya@college.edu', dept: 'Mechanical', year: 1, phone: '9876543213' },
    { id: 'STU005', name: 'Vikram Reddy', email: 'vikram@college.edu', dept: 'Computer Science', year: 3, phone: '9876543214' },
    { id: 'STU006', name: 'Sneha Nair', email: 'sneha@college.edu', dept: 'Electronics', year: 2, phone: '9876543215' },
    { id: 'STU007', name: 'Arjun Mehta', email: 'arjun@college.edu', dept: 'Civil', year: 1, phone: '9876543216' },
    { id: 'STU008', name: 'Diya Gupta', email: 'diya@college.edu', dept: 'Computer Science', year: 1, phone: '9876543217' },
    { id: 'STU009', name: 'Karthik Iyer', email: 'karthik@college.edu', dept: 'Mechanical', year: 2, phone: '9876543218' },
    { id: 'STU010', name: 'Meera Joshi', email: 'meera@college.edu', dept: 'Civil', year: 3, phone: '9876543219' },
  ];

  const faculty = [
    { id: 'FAC001', name: 'Dr. Rajesh Verma', email: 'rajesh@college.edu', dept: 'Computer Science', subject: 'Data Structures', phone: '9876543220' },
    { id: 'FAC002', name: 'Prof. Sunita Rao', email: 'sunita@college.edu', dept: 'Computer Science', subject: 'Software Engineering', phone: '9876543221' },
    { id: 'FAC003', name: 'Dr. Anil Desai', email: 'anil@college.edu', dept: 'Electronics', subject: 'Digital Electronics', phone: '9876543222' },
    { id: 'FAC004', name: 'Prof. Lakshmi Menon', email: 'lakshmi@college.edu', dept: 'Mechanical', subject: 'Thermodynamics', phone: '9876543223' },
    { id: 'FAC005', name: 'Dr. Suresh Pillai', email: 'suresh@college.edu', dept: 'Civil', subject: 'Structural Analysis', phone: '9876543224' },
  ];

  const courses = [
    { code: 'CS201', name: 'Data Structures', dept: 'Computer Science', faculty: 'FAC001', credits: 4 },
    { code: 'CS301', name: 'Software Engineering', dept: 'Computer Science', faculty: 'FAC002', credits: 3 },
    { code: 'EC201', name: 'Digital Electronics', dept: 'Electronics', faculty: 'FAC003', credits: 4 },
    { code: 'ME201', name: 'Thermodynamics', dept: 'Mechanical', faculty: 'FAC004', credits: 3 },
    { code: 'CE301', name: 'Structural Analysis', dept: 'Civil', faculty: 'FAC005', credits: 4 },
    { code: 'CS101', name: 'Programming in C', dept: 'Computer Science', faculty: 'FAC001', credits: 3 },
  ];

  const attendance = {
    'STU001': { 'CS201': { total: 40, present: 36 }, 'CS301': { total: 38, present: 32 }, 'CS101': { total: 42, present: 40 } },
    'STU002': { 'CS201': { total: 40, present: 38 }, 'CS301': { total: 38, present: 35 }, 'CS101': { total: 42, present: 38 } },
    'STU003': { 'EC201': { total: 40, present: 30 } },
    'STU004': { 'ME201': { total: 36, present: 34 } },
    'STU005': { 'CS201': { total: 40, present: 28 }, 'CS301': { total: 38, present: 36 } },
    'STU006': { 'EC201': { total: 40, present: 37 } },
    'STU007': { 'CE301': { total: 35, present: 33 } },
    'STU008': { 'CS101': { total: 42, present: 39 } },
    'STU009': { 'ME201': { total: 36, present: 25 } },
    'STU010': { 'CE301': { total: 35, present: 32 } },
  };

  const results = {
    'STU001': [
      { code: 'CS201', name: 'Data Structures', internal: 28, external: 62, total: 90, grade: 'A' },
      { code: 'CS301', name: 'Software Engineering', internal: 24, external: 52, total: 76, grade: 'B' },
      { code: 'CS101', name: 'Programming in C', internal: 27, external: 58, total: 85, grade: 'A' },
    ],
    'STU002': [
      { code: 'CS201', name: 'Data Structures', internal: 26, external: 58, total: 84, grade: 'A' },
      { code: 'CS301', name: 'Software Engineering', internal: 22, external: 48, total: 70, grade: 'B' },
      { code: 'CS101', name: 'Programming in C', internal: 25, external: 55, total: 80, grade: 'A' },
    ],
    'STU003': [{ code: 'EC201', name: 'Digital Electronics', internal: 20, external: 42, total: 62, grade: 'C' }],
    'STU004': [{ code: 'ME201', name: 'Thermodynamics', internal: 25, external: 53, total: 78, grade: 'B' }],
    'STU005': [
      { code: 'CS201', name: 'Data Structures', internal: 18, external: 38, total: 56, grade: 'C' },
      { code: 'CS301', name: 'Software Engineering', internal: 26, external: 60, total: 86, grade: 'A' },
    ],
  };

  const notices = [
    { id: 1, title: 'Mid-Semester Exams Schedule Released', content: 'The mid-semester examination schedule for all departments has been published. Students are advised to check the notice board and download the schedule.', type: 'urgent', date: '2026-03-15', author: 'Admin' },
    { id: 2, title: 'Annual Sports Day - Register Now', content: 'Annual Sports Day will be held on March 25th. All interested students must register with their department sports coordinator before March 20th.', type: 'info', date: '2026-03-14', author: 'Admin' },
    { id: 3, title: 'Library New Timings', content: 'The college library will now be open from 8:00 AM to 9:00 PM on all working days, effective immediately.', type: 'general', date: '2026-03-12', author: 'Admin' },
    { id: 4, title: 'Workshop on Machine Learning', content: 'A two-day workshop on Machine Learning and AI will be conducted by the Computer Science department on March 28-29.', type: 'info', date: '2026-03-10', author: 'Prof. Sunita Rao' },
  ];

  const timetable = {
    'Computer Science': [
      ['09:00-10:00', 'CS201\nData Structures\nRoom 301', 'CS301\nSoftware Engg.\nRoom 302', 'CS101\nProgramming in C\nLab 1', 'CS201\nData Structures\nRoom 301', 'CS301\nSoftware Engg.\nRoom 302', 'CS101\nProgramming in C\nRoom 303'],
      ['10:00-11:00', 'CS301\nSoftware Engg.\nRoom 302', 'CS101\nProgramming in C\nLab 1', 'CS201\nData Structures\nRoom 301', 'CS301\nSoftware Engg.\nRoom 302', 'CS201\nData Structures\nRoom 301', '—'],
      ['11:00-11:15', 'BREAK', 'BREAK', 'BREAK', 'BREAK', 'BREAK', 'BREAK'],
      ['11:15-12:15', 'CS101\nProgramming in C\nRoom 303', 'CS201\nData Structures\nRoom 301', 'CS301\nSoftware Engg.\nRoom 302', 'CS101\nProgramming in C\nLab 1', 'CS301\nSoftware Engg.\nRoom 302', '—'],
      ['12:15-01:15', 'LUNCH', 'LUNCH', 'LUNCH', 'LUNCH', 'LUNCH', 'LUNCH'],
      ['01:15-02:15', 'Lab\nDS Lab\nLab 2', 'Lab\nSE Lab\nLab 3', 'Lab\nC Lab\nLab 1', 'Lab\nDS Lab\nLab 2', 'Lab\nSE Lab\nLab 3', '—'],
      ['02:15-03:15', 'Lab\nDS Lab\nLab 2', 'Lab\nSE Lab\nLab 3', 'Lab\nC Lab\nLab 1', 'Lab\nDS Lab\nLab 2', 'Lab\nSE Lab\nLab 3', '—'],
    ],
  };

  const users = {
    admin: { id: 'ADMIN', name: 'Administrator', password: 'admin123', role: 'admin' },
    faculty1: { id: 'FAC001', name: 'Dr. Rajesh Verma', password: 'faculty123', role: 'faculty' },
    faculty2: { id: 'FAC002', name: 'Prof. Sunita Rao', password: 'faculty123', role: 'faculty' },
    student1: { id: 'STU001', name: 'Aarav Sharma', password: 'student123', role: 'student' },
    student2: { id: 'STU002', name: 'Priya Patel', password: 'student123', role: 'student' },
  };

  localStorage.setItem('cms_students', JSON.stringify(students));
  localStorage.setItem('cms_faculty', JSON.stringify(faculty));
  localStorage.setItem('cms_courses', JSON.stringify(courses));
  localStorage.setItem('cms_attendance', JSON.stringify(attendance));
  localStorage.setItem('cms_results', JSON.stringify(results));
  localStorage.setItem('cms_notices', JSON.stringify(notices));
  localStorage.setItem('cms_timetable', JSON.stringify(timetable));
  localStorage.setItem('cms_users', JSON.stringify(users));
  localStorage.setItem('cms_initialized', 'true');
}

// ===== AUTHENTICATION =====
function login(userId, password, role) {
  const users = JSON.parse(localStorage.getItem('cms_users') || '{}');
  for (const key in users) {
    const user = users[key];
    if (user.id === userId && user.password === password && user.role === role) {
      sessionStorage.setItem('cms_current_user', JSON.stringify(user));
      return user;
    }
  }
  return null;
}

function getCurrentUser() {
  const user = sessionStorage.getItem('cms_current_user');
  return user ? JSON.parse(user) : null;
}

function logout() {
  sessionStorage.removeItem('cms_current_user');
  window.location.href = getBasePath() + 'login.html';
}

function requireAuth(requiredRole) {
  const user = getCurrentUser();
  if (!user) {
    window.location.href = getBasePath() + 'login.html';
    return null;
  }
  if (requiredRole && user.role !== requiredRole) {
    window.location.href = getBasePath() + 'login.html';
    return null;
  }
  return user;
}

// ===== UTILITY FUNCTIONS =====
function getBasePath() {
  const path = window.location.pathname;
  if (path.includes('/admin/') || path.includes('/faculty/') || path.includes('/student/')) {
    return '../';
  }
  return '';
}

function getData(key) {
  return JSON.parse(localStorage.getItem('cms_' + key) || '[]');
}

function setData(key, data) {
  localStorage.setItem('cms_' + key, JSON.stringify(data));
}

function generateId(prefix) {
  const items = getData(prefix === 'STU' ? 'students' : 'faculty');
  let maxNum = 0;
  items.forEach(item => {
    const num = parseInt(item.id.replace(prefix, ''));
    if (num > maxNum) maxNum = num;
  });
  return prefix + String(maxNum + 1).padStart(3, '0');
}

function getInitials(name) {
  return name.split(' ').map(word => word[0]).join('').toUpperCase().slice(0, 2);
}

function formatDate(dateStr) {
  const date = new Date(dateStr);
  return date.toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
}

// ===== TOAST NOTIFICATIONS =====
function showToast(message, type = 'success') {
  let container = document.querySelector('.toast-container');
  if (!container) {
    container = document.createElement('div');
    container.className = 'toast-container';
    document.body.appendChild(container);
  }

  const icons = { success: '✓', error: '✕', info: 'ℹ' };
  const toast = document.createElement('div');
  toast.className = `toast ${type}`;
  toast.innerHTML = `<span>${icons[type] || '✓'}</span><span class="toast-message">${message}</span>`;
  container.appendChild(toast);

  setTimeout(() => {
    toast.style.opacity = '0';
    toast.style.transform = 'translateX(100%)';
    toast.style.transition = '0.3s ease';
    setTimeout(() => toast.remove(), 300);
  }, 3000);
}

// ===== MODAL MANAGEMENT =====
function openModal(modalId) {
  const overlay = document.getElementById(modalId);
  if (overlay) {
    overlay.classList.add('active');
    document.body.style.overflow = 'hidden';
  }
}

function closeModal(modalId) {
  const overlay = document.getElementById(modalId);
  if (overlay) {
    overlay.classList.remove('active');
    document.body.style.overflow = '';
  }
}

// ===== SIDEBAR SETUP =====
function setupSidebar(role, activePage) {
  const user = getCurrentUser();
  if (!user) return;

  const sidebarMenus = {
    admin: [
      { section: 'Main', items: [
        { icon: '📊', label: 'Dashboard', href: 'dashboard.html', page: 'dashboard' },
      ]},
      { section: 'Management', items: [
        { icon: '🎓', label: 'Manage Students', href: 'manage-students.html', page: 'students' },
        { icon: '👨‍🏫', label: 'Manage Faculty', href: 'manage-faculty.html', page: 'faculty' },
        { icon: '📢', label: 'Manage Notices', href: 'manage-notices.html', page: 'notices' },
      ]},
    ],
    faculty: [
      { section: 'Main', items: [
        { icon: '📊', label: 'Dashboard', href: 'dashboard.html', page: 'dashboard' },
      ]},
      { section: 'Academics', items: [
        { icon: '📋', label: 'Take Attendance', href: 'take-attendance.html', page: 'attendance' },
        { icon: '📝', label: 'Upload Marks', href: 'upload-marks.html', page: 'marks' },
      ]},
    ],
    student: [
      { section: 'Main', items: [
        { icon: '📊', label: 'Dashboard', href: 'dashboard.html', page: 'dashboard' },
      ]},
      { section: 'Academics', items: [
        { icon: '📋', label: 'View Attendance', href: 'view-attendance.html', page: 'attendance' },
        { icon: '📝', label: 'View Results', href: 'view-results.html', page: 'results' },
        { icon: '📅', label: 'Timetable', href: 'timetable.html', page: 'timetable' },
      ]},
    ],
  };

  const menus = sidebarMenus[role] || [];
  let navHTML = '';

  menus.forEach(section => {
    navHTML += `<div class="nav-section"><div class="nav-section-title">${section.section}</div>`;
    section.items.forEach(item => {
      const isActive = item.page === activePage ? 'active' : '';
      navHTML += `<a href="${item.href}" class="nav-item ${isActive}"><span class="nav-icon">${item.icon}</span>${item.label}</a>`;
    });
    navHTML += '</div>';
  });

  const sidebar = document.querySelector('.sidebar');
  if (sidebar) {
    sidebar.innerHTML = `
      <div class="sidebar-logo">
        <div class="logo-icon">🎓</div>
        <span>CMS Portal</span>
      </div>
      ${navHTML}
      <div class="sidebar-footer">
        <div class="user-info">
          <div class="user-avatar">${getInitials(user.name)}</div>
          <div class="user-details">
            <div class="user-name">${user.name}</div>
            <div class="user-role">${user.role}</div>
          </div>
        </div>
        <a href="#" class="nav-item" onclick="logout(); return false;">
          <span class="nav-icon">🚪</span>Logout
        </a>
      </div>
    `;
  }
}

// ===== MOBILE MENU =====
function setupMobileMenu() {
  const btn = document.querySelector('.mobile-menu-btn');
  const sidebar = document.querySelector('.sidebar');
  if (btn && sidebar) {
    btn.addEventListener('click', () => {
      sidebar.classList.toggle('open');
    });
  }
}

// ===== NAVBAR SCROLL EFFECT =====
function setupNavbarScroll() {
  const navbar = document.querySelector('.navbar');
  if (navbar) {
    window.addEventListener('scroll', () => {
      navbar.classList.toggle('scrolled', window.scrollY > 50);
    });
  }
}

// ===== INIT =====
document.addEventListener('DOMContentLoaded', () => {
  initDemoData();
  setupNavbarScroll();
  setupMobileMenu();
});
