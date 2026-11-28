const state = {
  questions: [],
  filtered: [],
  selectedId: null,
  progress: { statuses: {}, favorites: [], notes: {}, quiz_scores: {} },
  kSelections: {},   // qid -> { idx: true/false }
  userInputs: {},    // qid -> { key: string }
  revealed: {},      // qid -> bool
  trapRevealed: {},  // qid -> bool
  examTicket: [],
  timerSec: 0,
  timerHandle: null,
};

const PROGRESS_STORAGE_KEY = "sozh_exam_progress_v1";

function loadLocalProgress() {
  try {
    const raw = localStorage.getItem(PROGRESS_STORAGE_KEY);
    if (raw) {
      const parsed = JSON.parse(raw);
      return {
        statuses: parsed.statuses || {},
        favorites: Array.isArray(parsed.favorites) ? parsed.favorites : [],
        notes: parsed.notes || {},
        quiz_scores: parsed.quiz_scores || {},
      };
    }
  } catch (_) {}
  return { statuses: {}, favorites: [], notes: {}, quiz_scores: {} };
}

function saveLocalProgress(progress) {
  try {
    localStorage.setItem(PROGRESS_STORAGE_KEY, JSON.stringify(progress));
  } catch (_) {}
}

async function init() {
  const savedTheme = localStorage.getItem("theme") || "dark";
  document.documentElement.setAttribute("data-theme", savedTheme);
  document.getElementById("themeToggle").textContent = savedTheme === "dark" ? "☀️" : "🌙";

  let questions = [];
  let cheatsheet = [];

  try {
    const [qResp, cResp] = await Promise.all([fetch("/api/questions"), fetch("/api/cheatsheet")]);
    if (qResp.ok && cResp.ok) {
      questions = (await qResp.json()).questions || [];
      cheatsheet = await cResp.json();
    } else {
      throw new Error("Fallback to static data.json");
    }
  } catch (_) {
    const bundle = await fetch("./data.json").then(r => r.json());
    questions = bundle.questions || [];
    cheatsheet = bundle.cheatsheet || [];
  }

  state.questions = questions;
  state.progress = loadLocalProgress();
  populateChapters();
  renderCheatsheet(cheatsheet);
  applyFilters();
  updateOverallProgress();

  if (state.filtered.length > 0) {
    selectQuestion(state.filtered[0].id);
  }

  bindEvents();
}

function bindEvents() {
  document.querySelectorAll(".tab-btn").forEach(btn => {
    btn.addEventListener("click", () => switchMode(btn.dataset.mode));
  });

  document.getElementById("themeToggle").addEventListener("click", () => {
    const cur = document.documentElement.getAttribute("data-theme");
    const next = cur === "dark" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", next);
    localStorage.setItem("theme", next);
    document.getElementById("themeToggle").textContent = next === "dark" ? "☀️" : "🌙";
  });

  ["searchInput", "filterSozh", "filterSubject", "filterLevel", "filterStatus", "filterChapter"]
    .forEach(id => {
      document.getElementById(id).addEventListener("input", applyFilters);
      document.getElementById(id).addEventListener("change", applyFilters);
    });

  document.getElementById("resetFilters").addEventListener("click", () => {
    document.getElementById("searchInput").value = "";
    document.getElementById("filterSozh").value = "all";
    document.getElementById("filterSubject").value = "all";
    document.getElementById("filterLevel").value = "all";
    document.getElementById("filterStatus").value = "all";
    document.getElementById("filterChapter").value = "all";
    document.querySelectorAll("#quickChips .chip").forEach(c => c.classList.toggle("active", c.dataset.chip === "all"));
    applyFilters();
  });

  document.getElementById("generateTicketBtn").addEventListener("click", generateExamTicket);

  const sidebar = document.getElementById("sidebarPane");
  const openDrawer = () => {
    switchMode("bank");
    sidebar?.classList.remove("mobile-collapsed");
  };
  const closeDrawer = () => {
    sidebar?.classList.add("mobile-collapsed");
  };

  document.getElementById("mobileOpenDrawerBtn")?.addEventListener("click", openDrawer);
  document.getElementById("closeDrawerBtn")?.addEventListener("click", closeDrawer);
  document.getElementById("prevQuestionBtn")?.addEventListener("click", () => stepQuestion(-1));
  document.getElementById("nextQuestionBtn")?.addEventListener("click", () => stepQuestion(1));

  // Mobile bottom navigation
  document.querySelectorAll(".mnav-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      const target = btn.dataset.mnav;
      if (target === "drawer") {
        openDrawer();
      } else {
        closeDrawer();
        switchMode(target);
      }
      document.querySelectorAll(".mnav-btn").forEach(b => b.classList.toggle("active", b === btn));
    });
  });

  // Quick filter chips
  document.querySelectorAll("#quickChips .chip").forEach(chip => {
    chip.addEventListener("click", () => {
      const val = chip.dataset.chip;
      document.getElementById("filterSozh").value = (val === "СӨЖ-2" || val === "СӨЖ-3") ? val : "all";
      document.getElementById("filterSubject").value = (val === "Java" || val === "Docker") ? val : "all";
      document.getElementById("filterLevel").value = (val === "К" || val === "Ф" || val === "С") ? val : "all";
      document.querySelectorAll("#quickChips .chip").forEach(c => c.classList.toggle("active", c === chip));
      applyFilters();
    });
  });
}

function stepQuestion(delta) {
  if (state.filtered.length === 0) return;
  const idx = state.filtered.findIndex(q => q.id === state.selectedId);
  const nextIdx = idx === -1 ? 0 : (idx + delta + state.filtered.length) % state.filtered.length;
  selectQuestion(state.filtered[nextIdx].id);
}

function switchMode(mode) {
  document.querySelectorAll(".tab-btn").forEach(b => b.classList.toggle("active", b.dataset.mode === mode));
  document.querySelectorAll(".mnav-btn").forEach(b => b.classList.toggle("active", b.dataset.mnav === mode));
  document.getElementById("bankView").classList.toggle("hidden", mode !== "bank");
  document.getElementById("examView").classList.toggle("hidden", mode !== "exam");
  document.getElementById("cheatsheetView").classList.toggle("hidden", mode !== "cheatsheet");

  if (mode === "exam" && state.examTicket.length === 0) {
    generateExamTicket();
  }
}

function populateChapters() {
  const select = document.getElementById("filterChapter");
  const seen = new Set();
  state.questions.forEach(q => {
    const key = `${q.subject} · ${q.chapter_title}`;
    if (!seen.has(key)) {
      seen.add(key);
      const opt = document.createElement("option");
      opt.value = key;
      opt.textContent = key;
      select.appendChild(opt);
    }
  });
}

function applyFilters() {
  const term = document.getElementById("searchInput").value.trim().toLowerCase();
  const sozh = document.getElementById("filterSozh").value;
  const subject = document.getElementById("filterSubject").value;
  const level = document.getElementById("filterLevel").value;
  const status = document.getElementById("filterStatus").value;
  const chapter = document.getElementById("filterChapter").value;

  state.filtered = state.questions.filter(q => {
    if (sozh !== "all" && q.sozh !== sozh) return false;
    if (subject !== "all" && q.subject !== subject) return false;
    if (level !== "all" && q.level !== level) return false;
    if (chapter !== "all" && `${q.subject} · ${q.chapter_title}` !== chapter) return false;

    const st = state.progress.statuses[q.id] || "unseen";
    const isFav = (state.progress.favorites || []).includes(q.id);
    if (status === "unseen" && st !== "unseen") return false;
    if (status === "mastered" && st !== "mastered") return false;
    if (status === "review" && st !== "review") return false;
    if (status === "fav" && !isFav) return false;

    if (term) {
      const hay = [
        q.id, q.chapter_title, q.sozh, q.subject,
        q.requirement || "",
        ...(q.blocks || []).map(b => b.content || ""),
        ...(q.statements || []).map(s => s.text || ""),
      ].join(" ").toLowerCase();
      if (!hay.includes(term)) return false;
    }
    return true;
  });

  document.getElementById("filteredCount").textContent = `${state.filtered.length} сұрақ`;
  const sheetBadge = document.getElementById("sheetCountBadge");
  if (sheetBadge) sheetBadge.textContent = `${state.filtered.length} сұрақ`;
  renderQuestionList();
}

function renderQuestionList() {
  const list = document.getElementById("questionList");
  list.innerHTML = "";
  if (state.filtered.length === 0) {
    list.innerHTML = `<div class="muted" style="padding:14px;">Сұрақ табылмады.</div>`;
    return;
  }

  state.filtered.forEach(q => {
    const st = state.progress.statuses[q.id];
    const isFav = (state.progress.favorites || []).includes(q.id);
    const icon = st === "mastered" ? "✅" : st === "review" ? "🔁" : "";
    const star = isFav ? "⭐" : "";

    const div = document.createElement("div");
    div.className = `q-item ${q.id === state.selectedId ? "active" : ""}`;
    div.innerHTML = `
      <div class="q-item-top">
        <span class="q-id">${icon} ${star} ${q.id}</span>
        <div class="q-badges">
          <span class="badge ${q.subject === "Java" ? "badge-java" : "badge-docker"}">${q.subject}</span>
          <span class="badge badge-${q.level}">${q.level} · ${q.points}ұ</span>
        </div>
      </div>
      <div class="q-sub">${q.sozh} · ${q.chapter_title}</div>
    `;
    div.addEventListener("click", () => selectQuestion(q.id));
    list.appendChild(div);
  });
}

function selectQuestion(qid) {
  state.selectedId = qid;
  const mobId = document.getElementById("mobileSelectedId");
  if (mobId) mobId.textContent = qid;
  const mobIdx = document.getElementById("mobileQuestionIndex");
  if (mobIdx) {
    const pos = state.filtered.findIndex(x => x.id === qid);
    mobIdx.textContent = pos >= 0 ? `${pos + 1} / ${state.filtered.length}` : `${state.filtered.length}`;
  }
  const sidebar = document.getElementById("sidebarPane");
  if (sidebar && window.innerWidth <= 920) {
    sidebar.classList.add("mobile-collapsed");
    document.querySelectorAll(".mnav-btn").forEach(b => b.classList.toggle("active", b.dataset.mnav === "bank"));
  }
  renderQuestionList();
  const q = state.questions.find(x => x.id === qid);
  const pane = document.getElementById("questionDetail");
  if (!q) return;
  pane.innerHTML = "";
  pane.appendChild(buildQuestionCard(q));
  pane.scrollTop = 0;
  if (window.innerWidth <= 920) {
    window.scrollTo({ top: 0, behavior: "smooth" });
  }
}

function buildQuestionCard(q, inExam = false) {
  const wrapper = document.createElement("div");

  const st = state.progress.statuses[q.id] || "none";
  const isFav = (state.progress.favorites || []).includes(q.id);

  // Header
  const headerCard = document.createElement("div");
  headerCard.className = "card";
  headerCard.innerHTML = `
    <div class="q-header">
      <div>
        <div class="q-badges">
          <span class="badge">${q.sozh}</span>
          <span class="badge ${q.subject === "Java" ? "badge-java" : "badge-docker"}">${q.subject}</span>
          <span class="badge badge-${q.level}">${levelFullName(q.level)} (${q.points} ұпай)</span>
        </div>
        <h2>${q.id} — ${q.chapter_title}</h2>
      </div>
      <div class="q-actions">
        <button class="btn ${st === "mastered" ? "success" : ""}" data-act="mastered">✅ Меңгердім</button>
        <button class="btn ${st === "review" ? "warn" : ""}" data-act="review">🔁 Қайталау</button>
        <button class="btn" data-act="fav">${isFav ? "⭐ Таңдаулы" : "☆ Таңдаулы"}</button>
      </div>
    </div>
  `;

  headerCard.querySelector('[data-act="mastered"]').addEventListener("click", () =>
    updateStatus(q.id, st === "mastered" ? "none" : "mastered", inExam));
  headerCard.querySelector('[data-act="review"]').addEventListener("click", () =>
    updateStatus(q.id, st === "review" ? "none" : "review", inExam));
  headerCard.querySelector('[data-act="fav"]').addEventListener("click", () =>
    toggleFav(q.id, inExam));

  // Blocks (description + code)
  (q.blocks || []).forEach(b => {
    if (b.label) {
      const lbl = document.createElement("div");
      lbl.className = "block-label";
      lbl.textContent = b.label;
      headerCard.appendChild(lbl);
    }
    if (b.type === "code") {
      const pre = document.createElement("pre");
      pre.className = "code-block highlight";
      pre.innerHTML = b.highlighted || escapeHtml(b.content);
      headerCard.appendChild(pre);
    } else {
      const div = document.createElement("div");
      div.className = "prose-block";
      div.textContent = b.content;
      headerCard.appendChild(div);
    }
  });

  if (q.requirement) {
    const lbl = document.createElement("div");
    lbl.className = "block-label";
    lbl.textContent = "Талап (Requirement)";
    const req = document.createElement("div");
    req.className = "prose-block";
    req.textContent = q.requirement;
    headerCard.appendChild(lbl);
    headerCard.appendChild(req);
  }

  wrapper.appendChild(headerCard);

  // Body by level
  if (q.level === "К") {
    wrapper.appendChild(buildCognitiveSection(q));
  } else if (q.level === "Ф") {
    wrapper.appendChild(buildFunctionalSection(q));
  } else if (q.level === "С") {
    wrapper.appendChild(buildSystemSection(q));
  }

  return wrapper;
}

function buildCognitiveSection(q) {
  const card = document.createElement("div");
  card.className = "card";
  const selections = state.kSelections[q.id] || {};
  const isRevealed = !!state.revealed[q.id];

  const toolbar = document.createElement("div");
  toolbar.className = "toolbar-row";
  toolbar.innerHTML = `
    <strong>Тұжырымдарды бағалаңыз (ДҰРЫС / ДҰРЫС ЕМЕС) және себебін ойлаңыз:</strong>
    <div style="display:flex; gap:8px; align-items:center;">
      <span id="kScore_${q.id}" class="muted"></span>
      <button class="btn primary" id="kCheckBtn_${q.id}">${isRevealed ? "Жауапты жасыру" : "✓ Тексеру және жауапты көру"}</button>
    </div>
  `;
  card.appendChild(toolbar);

  let earned = 0;
  let answeredCount = 0;

  (q.statements || []).forEach((s, idx) => {
    const userChoice = selections[idx];
    const sDiv = document.createElement("div");
    let cls = "stmt-card";
    if (isRevealed && userChoice !== undefined) {
      cls += userChoice === s.is_true ? " correct" : " wrong";
      if (userChoice === s.is_true) earned += s.points;
      answeredCount++;
    }
    sDiv.className = cls;

    sDiv.innerHTML = `
      <div class="stmt-head">
        <div class="stmt-text">${s.num}. ${escapeHtml(s.text)}</div>
        <div class="stmt-pts">${s.points} ұпай</div>
      </div>
      <div class="tf-controls">
        <button class="tf-btn ${userChoice === true ? "selected-true" : ""}" data-val="true">ДҰРЫС</button>
        <button class="tf-btn ${userChoice === false ? "selected-false" : ""}" data-val="false">ДҰРЫС ЕМЕС</button>
        <input type="text" class="reason-input" data-inp="k_${idx}" value="${escapeHtml((state.userInputs[q.id] || {})[`k_${idx}`] || "")}" placeholder="Өз негіздемеңізді жазып жаттығыңыз (міндетті емес)..." />
      </div>
      ${isRevealed ? `
        <div class="answer-box">
          <strong>Жауабы: ${s.is_true ? "✅ ДҰРЫС" : "❌ ДҰРЫС ЕМЕС"}</strong><br/>
          ${escapeHtml(s.explanation)}
        </div>
      ` : ""}
    `;

    sDiv.querySelectorAll(".tf-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        state.kSelections[q.id] = state.kSelections[q.id] || {};
        state.kSelections[q.id][idx] = btn.dataset.val === "true";
        refreshCurrentQuestion(q);
      });
    });
    sDiv.querySelector(".reason-input").addEventListener("input", e => {
      state.userInputs[q.id] = state.userInputs[q.id] || {};
      state.userInputs[q.id][`k_${idx}`] = e.target.value;
    });

    card.appendChild(sDiv);
  });

  if (isRevealed) {
    const scoreEl = card.querySelector(`#kScore_${q.id}`);
    scoreEl.textContent = answeredCount > 0 ? `Сіздің балл: ${earned} / 24` : "Толық жауап ашылды";
  }

  card.querySelector(`#kCheckBtn_${q.id}`).addEventListener("click", () => {
    state.revealed[q.id] = !state.revealed[q.id];
    refreshCurrentQuestion(q);
  });

  return card;
}

function buildFunctionalSection(q) {
  const card = document.createElement("div");
  card.className = "card";
  const isRevealed = !!state.revealed[q.id];

  const toolbar = document.createElement("div");
  toolbar.className = "toolbar-row";
  toolbar.innerHTML = `
    <strong>Қадамдап орындалу кестесі (8 жол × 4 = 32 ұпай):</strong>
    <button class="btn primary">${isRevealed ? "Жауаптарды жасыру" : "👁 Барлық жауапты көрсету"}</button>
  `;
  toolbar.querySelector("button").addEventListener("click", () => {
    state.revealed[q.id] = !state.revealed[q.id];
    refreshCurrentQuestion(q);
  });
  card.appendChild(toolbar);

  const wrap = document.createElement("div");
  wrap.className = "table-wrap";
  const headers = q.table_headers || ["№", "Код", "Күй / Мәндер", "Шығыс / Нәтиже"];
  const thHtml = headers.map(h => `<th>${escapeHtml(h)}</th>`).join("");

  const rowsHtml = (q.rows || []).map((r, rIdx) => {
    const hCode = headers[q.has_where ? 2 : 1] || "Код";
    const hCol0 = headers[q.has_where ? 3 : 2] || "Күй / Мәндер";
    const hCol1 = headers[q.has_where ? 4 : 3] || "Шығыс / Нәтиже";
    const whereCell = q.has_where ? `<td data-label="${escapeHtml(headers[1] || "Қайда")}"><code>${escapeHtml(r.where || "")}</code></td>` : "";
    const exp0 = (r.expected && r.expected[0]) || "";
    const exp1 = (r.expected && r.expected[1]) || "";
    const val0 = (state.userInputs[q.id] || {})[`f_${rIdx}_0`] || "";
    const val1 = (state.userInputs[q.id] || {})[`f_${rIdx}_1`] || "";
    return `
      <tr>
        <td data-label="№"><strong>${r.num}</strong></td>
        ${whereCell}
        <td data-label="${escapeHtml(hCode)}"><code>${escapeHtml(r.code)}</code></td>
        <td data-label="${escapeHtml(hCol0)}">
          <textarea class="cell-input" data-inp="f_${rIdx}_0" placeholder="Жауабыңыз...">${escapeHtml(val0)}</textarea>
          ${isRevealed ? `<div class="model-answer">${escapeHtml(exp0)}</div>` : ""}
        </td>
        <td data-label="${escapeHtml(hCol1)}">
          <textarea class="cell-input" data-inp="f_${rIdx}_1" placeholder="Жауабыңыз...">${escapeHtml(val1)}</textarea>
          ${isRevealed ? `<div class="model-answer">${escapeHtml(exp1)}</div>` : ""}
        </td>
      </tr>
    `;
  }).join("");

  wrap.innerHTML = `
    <table class="exam-table">
      <thead><tr>${thHtml}</tr></thead>
      <tbody>${rowsHtml}</tbody>
    </table>
  `;
  wrap.querySelectorAll("textarea.cell-input").forEach(ta => {
    ta.addEventListener("input", e => {
      state.userInputs[q.id] = state.userInputs[q.id] || {};
      state.userInputs[q.id][ta.dataset.inp] = e.target.value;
    });
  });
  card.appendChild(wrap);

  if (isRevealed && q.summary) {
    const sum = document.createElement("div");
    sum.className = "defense-box";
    sum.innerHTML = `<strong>Ауызша түсіндіру / Маңызды ескерту:</strong>\n${escapeHtml(q.summary)}`;
    card.appendChild(sum);
  }

  return card;
}

function buildSystemSection(q) {
  const card = document.createElement("div");
  card.className = "card";
  const isRevealed = !!state.revealed[q.id];
  const isTrap = !!state.trapRevealed[q.id];

  const toolbar = document.createElement("div");
  toolbar.className = "toolbar-row";
  toolbar.innerHTML = `
    <strong>4 тест-сценарий (32 ұпай) + Қорғау (12 ұпай):</strong>
    <div style="display:flex; gap:8px; flex-wrap:wrap;">
      <button class="btn warn" data-act="trap">${isTrap ? "Кеңесті жасыру" : "💡 Жасырын қате / Негізгі ой"}</button>
      <button class="btn primary" data-act="reveal">${isRevealed ? "Үлгі жауапты жасыру" : "👁 Үлгі 4 тест + Қорғауды көру"}</button>
    </div>
  `;

  toolbar.querySelector('[data-act="trap"]').addEventListener("click", () => {
    state.trapRevealed[q.id] = !state.trapRevealed[q.id];
    refreshCurrentQuestion(q);
  });
  toolbar.querySelector('[data-act="reveal"]').addEventListener("click", () => {
    state.revealed[q.id] = !state.revealed[q.id];
    refreshCurrentQuestion(q);
  });
  card.appendChild(toolbar);

  if (isTrap || isRevealed) {
    const trap = document.createElement("div");
    trap.className = "trap-box";
    trap.innerHTML = `<strong>🔍 Басты түйін / Жасырын қате:</strong><br/>${escapeHtml(q.bug_note || "")}`;
    card.appendChild(trap);
  }

  const wrap = document.createElement("div");
  wrap.className = "table-wrap";
  const rowsHtml = (q.scenarios || []).map((sc, sIdx) => {
    const v0 = (state.userInputs[q.id] || {})[`s_${sIdx}_0`] || "";
    const v1 = (state.userInputs[q.id] || {})[`s_${sIdx}_1`] || "";
    const v2 = (state.userInputs[q.id] || {})[`s_${sIdx}_2`] || "";
    return `
    <tr>
      <td data-label="№"><strong>${sc.num}</strong></td>
      <td data-label="Кіріс / Бастапқы шарт">
        <textarea class="cell-input" data-inp="s_${sIdx}_0" placeholder="Кіріс / Бастапқы шарт...">${escapeHtml(v0)}</textarea>
        ${isRevealed ? `<div class="model-answer">${escapeHtml(sc.input)}</div>` : ""}
      </td>
      <td data-label="Күтілетін нәтиже">
        <textarea class="cell-input" data-inp="s_${sIdx}_1" placeholder="Күтілетін нәтиже...">${escapeHtml(v1)}</textarea>
        ${isRevealed ? `<div class="model-answer">${escapeHtml(sc.expected)}</div>` : ""}
      </td>
      <td data-label="Тест нені тексереді">
        <textarea class="cell-input" data-inp="s_${sIdx}_2" placeholder="Нені тексереді...">${escapeHtml(v2)}</textarea>
        ${isRevealed ? `<div class="model-answer">${escapeHtml(sc.checks)}</div>` : ""}
      </td>
    </tr>
  `;}).join("");

  wrap.innerHTML = `
    <table class="exam-table">
      <thead>
        <tr>
          <th>№</th>
          <th>Кіріс мәні / Бастапқы шарт немесе әрекет</th>
          <th>Күтілетін нәтиже</th>
          <th>Тест нені тексереді</th>
        </tr>
      </thead>
      <tbody>${rowsHtml}</tbody>
    </table>
  `;
  wrap.querySelectorAll("textarea.cell-input").forEach(ta => {
    ta.addEventListener("input", e => {
      state.userInputs[q.id] = state.userInputs[q.id] || {};
      state.userInputs[q.id][ta.dataset.inp] = e.target.value;
    });
  });
  card.appendChild(wrap);

  if (isRevealed && q.defense) {
    const def = document.createElement("div");
    def.className = "defense-box";
    def.innerHTML = `<strong>🎤 Емтихан алушыға қорғау (12 ұпай):</strong>\n${escapeHtml(q.defense)}`;
    card.appendChild(def);
  }

  return card;
}

function refreshCurrentQuestion(q) {
  if (!document.getElementById("bankView").classList.contains("hidden")) {
    const pane = document.getElementById("questionDetail");
    const scrollY = pane.scrollTop;
    pane.innerHTML = "";
    pane.appendChild(buildQuestionCard(q, false));
    pane.scrollTop = scrollY;
  } else {
    renderExamTicket();
  }
}

function updateStatus(qid, status, inExam) {
  if (status === "none") {
    delete state.progress.statuses[qid];
  } else {
    state.progress.statuses[qid] = status;
  }
  saveLocalProgress(state.progress);
  updateOverallProgress();
  applyFilters();
  const q = state.questions.find(x => x.id === qid);
  if (q) refreshCurrentQuestion(q);
}

function toggleFav(qid, inExam) {
  const favs = new Set(state.progress.favorites || []);
  if (favs.has(qid)) {
    favs.delete(qid);
  } else {
    favs.add(qid);
  }
  state.progress.favorites = Array.from(favs).sort();
  saveLocalProgress(state.progress);
  applyFilters();
  const q = state.questions.find(x => x.id === qid);
  if (q) refreshCurrentQuestion(q);
}

function updateOverallProgress() {
  const mastered = Object.values(state.progress.statuses || {}).filter(v => v === "mastered").length;
  const total = state.questions.length || 180;
  document.getElementById("progressCount").textContent = `${mastered} / ${total}`;
  document.getElementById("progressBarFill").style.width = `${Math.round((mastered / total) * 100)}%`;
}

async function generateExamTicket() {
  const sozh = document.getElementById("examSozh").value;
  const subject = document.getElementById("examSubject").value;

  const filtered = state.questions.filter(q =>
    (sozh === "all" || q.sozh === sozh) && (subject === "all" || q.subject === subject)
  );
  const ticket = [];
  for (const lvl of ["К", "Ф", "С"]) {
    const pool = filtered.filter(q => q.level === lvl);
    if (pool.length > 0) {
      ticket.push(pool[Math.floor(Math.random() * pool.length)]);
    }
  }
  state.examTicket = ticket;

  clearInterval(state.timerHandle);
  state.timerSec = 0;
  updateTimerDisplay();
  state.timerHandle = setInterval(() => {
    state.timerSec++;
    updateTimerDisplay();
  }, 1000);

  renderExamTicket();
}

function renderExamTicket() {
  const container = document.getElementById("examTicketContainer");
  container.innerHTML = "";
  state.examTicket.forEach(q => {
    container.appendChild(buildQuestionCard(q, true));
  });
}

function updateTimerDisplay() {
  const m = String(Math.floor(state.timerSec / 60)).padStart(2, "0");
  const s = String(state.timerSec % 60).padStart(2, "0");
  document.getElementById("examTimer").textContent = `${m}:${s}`;
}

function renderCheatsheet(sections) {
  const grid = document.getElementById("cheatsheetContent");
  grid.innerHTML = "";
  (sections || []).forEach(sec => {
    const card = document.createElement("div");
    card.className = "card";
    const itemsHtml = sec.points.map(p => `<li>${escapeHtml(p)}</li>`).join("");
    card.innerHTML = `
      <span class="badge ${sec.subject === "Java" ? "badge-java" : "badge-docker"}">${sec.subject}</span>
      <h3 style="margin:8px 0;">${escapeHtml(sec.title)}</h3>
      <ul style="padding-left:18px; margin:0; display:flex; flex-direction:column; gap:6px; font-size:0.88rem;">
        ${itemsHtml}
      </ul>
    `;
    grid.appendChild(card);
  });
}

function levelFullName(lvl) {
  if (lvl === "К") return "Когнитивтік деңгей";
  if (lvl === "Ф") return "Функционалдық деңгей";
  if (lvl === "С") return "Жүйелік деңгей";
  return lvl;
}

function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

init();
