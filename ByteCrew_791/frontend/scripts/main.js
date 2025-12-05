import ApiService from "../services/apiService.js";

const educatorTab = document.getElementById("educatorTab");
const teachersTab = document.getElementById("teachersTab");
const insightsTab  = document.getElementById("insightsTab");
const educatorSection = document.getElementById("educatorSection");
const teachersSection = document.getElementById("teachersSection");
const insightsSection  = document.getElementById("insightsSection");

const gradesTableBody = document.querySelector("#gradesTable tbody");
const teachersTableBody = document.querySelector("#teachersTable tbody");
const addGradeBtn = document.getElementById("addGradeBtn");
const addTeacherBtn = document.getElementById("addTeacherBtn");

const modal = document.getElementById("gradeModal");
const teacherModal = document.getElementById("teacherModal");
const closeModalBtn = document.getElementById("closeModalBtn");
const closeTeacherModalBtn = document.getElementById("closeTeacherModalBtn");
const gradeForm = document.getElementById("gradeForm");
const teacherForm = document.getElementById("teacherForm");
const modalTitle = document.getElementById("modalTitle");
const teacherModalTitle = document.getElementById("teacherModalTitle");

const studentFilter = document.getElementById("studentFilter");
const lowMarkInput = document.getElementById("lowMarkInput");
const refreshInsightsBtn = document.getElementById("refreshInsightsBtn");

const bySubjectCtx = document.getElementById("bySubjectChart");
const trendCtx     = document.getElementById("trendChart");
const goalCtx      = document.getElementById("goalChart");
let bySubjectChart, trendChart, goalChart;

let editId = null;
let editTeacherId = null;
let grades = [];
let teachers = [];

document.addEventListener("DOMContentLoaded", () => {
  attachTabHandlers();
  loadGrades();
  loadTeachers();
});

function attachTabHandlers() {
  educatorTab.addEventListener("click", (e) => {
    e.preventDefault();
    setActiveTab("educator");
  });
  teachersTab.addEventListener("click", (e) => {
    e.preventDefault();
    setActiveTab("teachers");
  });
  insightsTab.addEventListener("click", (e) => {
    e.preventDefault();
    setActiveTab("insights");
    renderInsights();
  });
}

function setActiveTab(tab) {
  educatorTab.classList.toggle("active", tab === "educator");
  teachersTab.classList.toggle("active", tab === "teachers");
  insightsTab.classList.toggle("active", tab === "insights");
  educatorSection.classList.toggle("hidden", tab !== "educator");
  teachersSection.classList.toggle("hidden", tab !== "teachers");
  insightsSection.classList.toggle("hidden", tab !== "insights");
}

addGradeBtn.addEventListener("click", () => openModal());
closeModalBtn.addEventListener("click", closeModal);
window.addEventListener("click", (e) => { 
  if (e.target === modal) closeModal(); 
  if (e.target === teacherModal) closeTeacherModal();
});

function openModal(row = null) {
  modal.style.display = "flex";
  if (row) {
    editId = row.id;
    modalTitle.textContent = "Update Scores";
    gradeForm.student.value = row.student || "";
    gradeForm.maths.value = row.maths ?? "";
    gradeForm.science.value = row.science ?? "";
    gradeForm.social.value = row.social ?? "";
    gradeForm.sanskrit.value = row.sanskrit ?? "";
    gradeForm.goal.value = row.goal ?? "";
  } else {
    modalTitle.textContent = "Add Scores";
    gradeForm.reset();
    editId = null;
  }
}

function closeModal() {
  modal.style.display = "none";
  editId = null;
}

gradeForm.addEventListener("submit", async (e) => {
  e.preventDefault();

  const payload = {
    id: editId || String(Date.now()),
    student: gradeForm.student.value.trim(),
    maths: Number(gradeForm.maths.value),
    science: Number(gradeForm.science.value),
    social: Number(gradeForm.social.value),
    sanskrit: Number(gradeForm.sanskrit.value),
    goal: gradeForm.goal.value ? Number(gradeForm.goal.value) : null
  };

  if (!payload.student) return;

  try {
    if (editId) {
      await ApiService.put(`/grades/${encodeURIComponent(editId)}`, payload);
    } else {
      await ApiService.post("/grades/", payload);
    }
    closeModal();
    await loadGrades();
  } catch (err) {
    console.error("Save failed:", err);
  }
});

async function loadGrades() {
  try {
    const data = await ApiService.get("/grades/");
    grades = Array.isArray(data) ? data : [];
    renderTable(grades);
    rebuildStudentFilter(grades);
    if (!insightsSection.classList.contains("hidden")) renderInsights();
  } catch (err) {
    gradesTableBody.innerHTML = `<tr><td colspan="7" class="error-text">Failed to load.</td></tr>`;
  }
}

function renderTable(rows) {
  if (!rows.length) {
    gradesTableBody.innerHTML = `<tr><td colspan="7">No records yet.</td></tr>`;
    return;
  }
  gradesTableBody.innerHTML = rows.map(g => `
    <tr data-id="${escapeAttr(g.id)}">
      <td>${escapeHtml(g.student)}</td>
      <td>${g.maths}</td>
      <td>${g.science}</td>
      <td>${g.social}</td>
      <td>${g.sanskrit}</td>
      <td>${g.goal ?? "—"}</td>
      <td>
        <button class="btn-icon" data-action="edit"><i class="fa-solid fa-pen"></i></button>
        <button class="btn-icon" data-action="delete"><i class="fa-solid fa-trash"></i></button>
      </td>
    </tr>
  `).join("");
}

gradesTableBody.addEventListener("click", async (e) => {
  const btn = e.target.closest("button[data-action]");
  if (!btn) return;
  const row = btn.closest("tr");
  const id = row?.dataset.id;

  if (btn.dataset.action === "edit") {
    const g = grades.find(x => x.id === id);
    openModal(g);
  } else if (btn.dataset.action === "delete") {
    await ApiService.delete(`/grades/${encodeURIComponent(id)}`);
    await loadGrades();
  }
});

refreshInsightsBtn.addEventListener("click", renderInsights);
studentFilter.addEventListener("change", renderInsights);

function rebuildStudentFilter(rows) {
  const prev = studentFilter.value;
  const names = [...new Set(rows.map(r => r.student))].sort();
  studentFilter.innerHTML = `<option value="">All students</option>` +
    names.map(n => `<option value="${escapeAttr(n)}">${escapeHtml(n)}</option>`).join("");
  if (names.includes(prev)) studentFilter.value = prev;
}

function renderInsights() {
  const lowCut = Number(lowMarkInput.value) || 60;
  const selected = studentFilter.value;
  const data = selected ? grades.filter(g => g.student === selected) : grades;

  // Destroy old charts
  if (bySubjectChart) bySubjectChart.destroy();
  if (trendChart) trendChart.destroy();
  if (goalChart) goalChart.destroy();

  // Bar chart: Subject averages
  const subjects = ["maths", "science", "social", "sanskrit"];
  const avgValues = subjects.map(sub => avg(data.map(s => s[sub])));

  bySubjectChart = new Chart(bySubjectCtx, {
    type: "bar",
    data: { labels: subjects, datasets: [{ label: "Average Score", data: avgValues }] },
    options: { scales: { y: { beginAtZero: true, max: 100 }}}
  });

  // Bar chart: Student overall averages
  const trendData = grades.map(s => avg([s.maths, s.science, s.social, s.sanskrit]));
  trendChart = new Chart(trendCtx, {
    type: "bar",
    data: { labels: grades.map(s => s.student), datasets: [{ label:"Overall Avg Score", data: trendData }] },
    options: { scales: { y: { beginAtZero: true, max: 100 }}}
  });

  // Doughnut chart: Goals
  let met = 0, below = 0, none = 0;
  grades.forEach(g => {
    if (!g.goal) { none++; return; }
    avg([g.maths, g.science, g.social, g.sanskrit]) >= g.goal ? met++ : below++;
  });
  goalChart = new Chart(goalCtx, {
    type: "doughnut",
    data: { labels:["Met","Below","No Goal"], datasets:[{ data:[met,below,none] }] }
  });

  // At-risk list
  const riskList = document.getElementById("atRiskList");
  const atRisk = grades
    .map(s => ({ student: s.student, avg: avg([s.maths,s.science,s.social,s.sanskrit]) }))
    .filter(x => x.avg < lowCut)
    .sort((a,b)=>a.avg - b.avg);

  riskList.innerHTML = atRisk.length
    ? atRisk.map(x => `<li><strong>${escapeHtml(x.student)}</strong> (Avg ${x.avg.toFixed(1)})</li>`).join("")
    : `<li>No one below ${lowCut}</li>`;
}

// utils
function avg(arr) { return arr.length ? arr.reduce((s,x)=>s+Number(x),0)/arr.length : 0; }
function escapeHtml(str="") { return String(str).replace(/</g,"&lt;").replace(/>/g,"&gt;"); }
function escapeAttr(str="") { return String(str).replace(/"/g,"&quot;"); }
// Teacher functionality
addTeacherBtn.addEventListener("click", () => openTeacherModal());
closeTeacherModalBtn.addEventListener("click", closeTeacherModal);

function openTeacherModal(teacher = null) {
  teacherModal.style.display = "flex";
  if (teacher) {
    editTeacherId = teacher.teacher_id;
    teacherModalTitle.textContent = "Update Teacher";
    teacherForm.teacherName.value = teacher.name || "";
    teacherForm.subjectHandled.value = teacher.subject_handled || "";
  } else {
    teacherModalTitle.textContent = "Add Teacher";
    teacherForm.reset();
    editTeacherId = null;
  }
}

function closeTeacherModal() {
  teacherModal.style.display = "none";
  editTeacherId = null;
}

teacherForm.addEventListener("submit", async (e) => {
  e.preventDefault();

  const payload = {
    teacher_id: editTeacherId || String(Date.now()),
    name: teacherForm.teacherName.value.trim(),
    subject_handled: teacherForm.subjectHandled.value
  };

  if (!payload.name || !payload.subject_handled) return;

  try {
    if (editTeacherId) {
      await ApiService.updateTeacher(editTeacherId, payload);
    } else {
      await ApiService.createTeacher(payload);
    }
    closeTeacherModal();
    await loadTeachers();
  } catch (err) {
    console.error("Save teacher failed:", err);
  }
});

async function loadTeachers() {
  try {
    const data = await ApiService.getTeachers();
    teachers = Array.isArray(data) ? data : [];
    renderTeachersTable(teachers);
  } catch (err) {
    teachersTableBody.innerHTML = `<tr><td colspan="4" class="error-text">Failed to load teachers.</td></tr>`;
  }
}

function renderTeachersTable(rows) {
  if (!rows.length) {
    teachersTableBody.innerHTML = `<tr><td colspan="4">No teachers yet.</td></tr>`;
    return;
  }
  teachersTableBody.innerHTML = rows.map(t => `
    <tr data-id="${escapeAttr(t.teacher_id)}">
      <td>${escapeHtml(t.teacher_id)}</td>
      <td>${escapeHtml(t.name)}</td>
      <td>${escapeHtml(t.subject_handled)}</td>
      <td>
        <button class="btn-icon" data-action="edit"><i class="fa-solid fa-pen"></i></button>
        <button class="btn-icon" data-action="delete"><i class="fa-solid fa-trash"></i></button>
      </td>
    </tr>
  `).join("");
}

teachersTableBody.addEventListener("click", async (e) => {
  const btn = e.target.closest("button[data-action]");
  if (!btn) return;
  const row = btn.closest("tr");
  const id = row?.dataset.id;

  if (btn.dataset.action === "edit") {
    const t = teachers.find(x => x.teacher_id === id);
    openTeacherModal(t);
  } else if (btn.dataset.action === "delete") {
    await ApiService.deleteTeacher(id);
    await loadTeachers();
  }
});