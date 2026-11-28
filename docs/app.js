const state = {
  questions: [],
  filtered: [],
  selectedId: null,
  progress: { statuses: {}, favorites: [], notes: {}, quiz_scores: {} },
  kSelections: {},
  userInputs: {},
  revealed: {},
  trapRevealed: {},
  examTicket: [],
  timerSec: 0,
  timerHandle: null,
  mobileTab: "bank", // 'bank' | 'catalog' | 'exam' | 'cheatsheet'
};

const PROGRESS_STORAGE_KEY = "sozh_exam_progress_v1";

const ICONS = {
  sun: `<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>`,
  moon: `<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>`,
  check: `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"/></svg>`,
  repeat: `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14"/><path d="m7 22-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/></svg>`,
  star: `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>`,
  starFill: `<svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" stroke="currentColor" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>`,
};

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
  document.getElementById("themeToggle").innerHTML = savedTheme === "dark" ? ICONS.sun : ICONS.moon;

  let questions = [];
  let cheatsheet = [];

  try {
    const [qResp, cResp] = await Promise.all([fetch("/api/questions"), fetch("/api/cheatsheet")]);
    if (qResp.ok && cResp.ok) {
      questions = (await qResp.json()).questions || [];
      cheatsheet = await cResp.json();
    } else {
      throw new Error("Fallback to static");
    }
  } catch (_) {
    const bundle = await fetch("./data.json?v=4").then(r => r.json());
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
  document.querySelectorAll(".seg-btn").forEach(btn => {
    btn.addEventListener("click", () => switchMode(btn.dataset.mode));
  });

  document.querySelectorAll(".mnav-btn").forEach(btn => {
    btn.addEventListener("click", () => switchMode(btn.dataset.mnav));
  });

  document.getElementById("themeToggle").addEventListener("click", () => {
    const cur = document.documentElement.getAttribute("data-theme");
    const next = cur === "dark" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", next);
    localStorage.setItem("theme", next);
    document.getElementById("themeToggle").innerHTML = next === "dark" ? ICONS.sun : ICONS.moon;
  });

  ["searchInput", "filterSozh", "filterSubject", "filterLevel", "filterStatus", "filterChapter"]
    .forEach(id => {
      document.getElementById(id).addEventListener("input", applyFilters);
      document.getElementById(id).addEventListener("change", applyFilters);
    });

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
  document.getElementById("prevQuestionBtn")?.addEventListener("click", () => stepQuestion(-1));
  document.getElementById("nextQuestionBtn")?.addEventListener("click", () => stepQuestion(1));
  document.getElementById("openCatalogBtn")?.addEventListener("click", () => {
    if (window.innerWidth <= 920) switchMode("catalog");
  });

  document.addEventListener("keydown", e => {
    if (["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement?.tagName)) return;
    if (state.mobileTab !== "bank") return;
    if (e.key === "ArrowLeft") stepQuestion(-1);
    if (e.key === "ArrowRight") stepQuestion(1);
  });
}

function stepQuestion(delta) {
  if (state.filtered.length === 0) return;
  const idx = state.filtered.findIndex(q => q.id === state.selectedId);
  const nextIdx = idx === -1 ? 0 : (idx + delta + state.filtered.length) % state.filtered.length;
  selectQuestion(state.filtered[nextIdx].id);
}

function switchMode(mode) {
  state.mobileTab = mode;
  const desktopMode = mode === "catalog" ? "bank" : mode;

  document.querySelectorAll(".seg-btn").forEach(b => b.classList.toggle("active", b.dataset.mode === desktopMode));
  document.querySelectorAll(".mnav-btn").forEach(b => b.classList.toggle("active", b.dataset.mnav === mode));

  const showWorkspace = mode === "bank" || mode === "catalog";
  document.getElementById("bankView").classList.toggle("hidden", !showWorkspace);
  document.getElementById("examView").classList.toggle("hidden", mode !== "exam");
  document.getElementById("cheatsheetView").classList.toggle("hidden", mode !== "cheatsheet");

  const catalogPane = document.getElementById("catalogPane");
  const detailPane = document.getElementById("detailPane");
  if (catalogPane && detailPane) {
    catalogPane.classList.toggle("mobile-hidden", mode !== "catalog");
    detailPane.classList.toggle("mobile-hidden", mode === "catalog");
  }

  if (mode === "exam" && state.examTicket.length === 0) {
    generateExamTicket();
  }
  window.scrollTo({ top: 0 });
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

  document.getElementById("filteredCount").textContent = `${state.filtered.length} тапсырма`;
  updateStepperLabel();
  renderQuestionList();
}

function updateStepperLabel() {
  const lbl = document.getElementById("currentQidLabel");
  const idxLbl = document.getElementById("currentQIndexLabel");
  if (lbl) lbl.textContent = state.selectedId || "—";
  if (idxLbl) {
    const pos = state.filtered.findIndex(x => x.id === state.selectedId);
    idxLbl.textContent = pos >= 0 ? `${pos + 1} / ${state.filtered.length}` : `${state.filtered.length}`;
  }
}

function renderQuestionList() {
  const list = document.getElementById("questionList");
  list.innerHTML = "";
  if (state.filtered.length === 0) {
    list.innerHTML = `<div class="muted" style="padding:16px;text-align:center;">Сұрақ табылмады.</div>`;
    return;
  }

  state.filtered.forEach(q => {
    const st = state.progress.statuses[q.id];
    const isFav = (state.progress.favorites || []).includes(q.id);
    const dotCls = st === "mastered" ? "mastered" : st === "review" ? "review" : "";

    const div = document.createElement("div");
    div.className = `q-item ${q.id === state.selectedId ? "active" : ""}`;
    div.innerHTML = `
      <div class="q-item-top">
        <span class="q-id">
          <span class="status-dot ${dotCls}"></span>
          ${q.id} ${isFav ? "★" : ""}
        </span>
        <div class="q-badges">
          <span class="badge ${q.subject === "Java" ? "badge-java" : "badge-docker"}">${q.subject}</span>
          <span class="badge badge-${q.level}">${q.level} · ${q.points}ұ</span>
        </div>
      </div>
      <div class="q-sub">${q.sozh} · ${q.chapter_title}</div>
    `;
    div.addEventListener("click", () => {
      selectQuestion(q.id);
      if (window.innerWidth <= 920) switchMode("bank");
    });
    list.appendChild(div);
  });
}

function selectQuestion(qid) {
  state.selectedId = qid;
  updateStepperLabel();
  renderQuestionList();
  const q = state.questions.find(x => x.id === qid);
  const pane = document.getElementById("questionDetail");
  const scrollWrap = document.getElementById("detailPane");
  if (!q || !pane) return;
  pane.innerHTML = "";
  pane.appendChild(buildQuestionCard(q));
  if (scrollWrap) scrollWrap.scrollTop = 0;
  if (window.innerWidth <= 920) window.scrollTo({ top: 0 });
}

function buildQuestionCard(q) {
  const wrapper = document.createElement("div");
  const st = state.progress.statuses[q.id] || "none";
  const isFav = (state.progress.favorites || []).includes(q.id);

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
        <button class="btn ${st === "mastered" ? "success" : ""}" data-act="mastered">${ICONS.check} Меңгердім</button>
        <button class="btn ${st === "review" ? "warn" : ""}" data-act="review">${ICONS.repeat} Қайталау</button>
        <button class="btn" data-act="fav" aria-label="Таңдаулы">${isFav ? ICONS.starFill : ICONS.star}</button>
      </div>
    </div>
  `;

  headerCard.querySelector('[data-act="mastered"]').addEventListener("click", () =>
    updateStatus(q.id, st === "mastered" ? "none" : "mastered"));
  headerCard.querySelector('[data-act="review"]').addEventListener("click", () =>
    updateStatus(q.id, st === "review" ? "none" : "review"));
  headerCard.querySelector('[data-act="fav"]').addEventListener("click", () =>
    toggleFav(q.id));

  (q.blocks || []).forEach(b => {
    if (b.type === "code") {
      const card = document.createElement("div");
      card.className = "code-card";
      const head = document.createElement("div");
      head.className = "code-card-head";
      head.innerHTML = `<span>${escapeHtml(b.label || (b.lang || "code").toUpperCase())}</span>`;
      const copyBtn = document.createElement("button");
      copyBtn.className = "copy-btn";
      copyBtn.textContent = "Көшіру";
      copyBtn.addEventListener("click", () => {
        navigator.clipboard?.writeText(b.content || "");
        copyBtn.textContent = "Көшірілді!";
        setTimeout(() => { copyBtn.textContent = "Көшіру"; }, 1200);
      });
      head.appendChild(copyBtn);

      const pre = document.createElement("pre");
      pre.className = "code-block highlight";
      pre.innerHTML = b.highlighted || escapeHtml(b.content);
      card.appendChild(head);
      card.appendChild(pre);
      headerCard.appendChild(card);
    } else {
      if (b.label) {
        const lbl = document.createElement("div");
        lbl.className = "block-label";
        lbl.textContent = b.label;
        headerCard.appendChild(lbl);
      }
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

  if (q.level === "К") wrapper.appendChild(buildCognitiveSection(q));
  else if (q.level === "Ф") wrapper.appendChild(buildFunctionalSection(q));
  else if (q.level === "С") wrapper.appendChild(buildSystemSection(q));

  return wrapper;
}

function buildCognitiveSection(q) {
  const card = document.createElement("div");
  card.className = "card";
  const selections = state.kSelections[q.id] || {};
  const isRevealed = !!state.revealed[q.id];

  let earned = 0;
  let answeredCount = 0;
  (q.statements || []).forEach((s, idx) => {
    if (selections[idx] !== undefined) {
      answeredCount++;
      if (selections[idx] === s.is_true) earned += s.points;
    }
  });

  const toolbar = document.createElement("div");
  toolbar.className = "toolbar-row";
  toolbar.innerHTML = `
    <strong>Тұжырымдарды бағалаңыз (5 сұрақ):</strong>
    <button class="btn primary" id="kCheckBtn_${q.id}">${isRevealed ? "Жауаптарды жасыру" : "Тексеру және жауапты көру"}</button>
  `;
  card.appendChild(toolbar);

  if (isRevealed) {
    const banner = document.createElement("div");
    banner.className = "score-banner";
    banner.innerHTML = `
      <span>Нәтиже</span>
      <span>${answeredCount > 0 ? `${earned} / 24 ұпай` : "Барлық жауап ашылды"}</span>
    `;
    card.appendChild(banner);
  }

  (q.statements || []).forEach((s, idx) => {
    const userChoice = selections[idx];
    const sDiv = document.createElement("div");
    let cls = "stmt-card";
    if (isRevealed && userChoice !== undefined) {
      cls += userChoice === s.is_true ? " correct" : " wrong";
    }
    sDiv.className = cls;

    const savedReason = (state.userInputs[q.id] || {})[`k_${idx}`] || "";
    sDiv.innerHTML = `
      <div class="stmt-head">
        <div class="stmt-text">${s.num}. ${escapeHtml(s.text)}</div>
        <span class="stmt-pts">${s.points} ұпай</span>
      </div>
      <div class="tf-controls">
        <button class="tf-btn ${userChoice === true ? "selected-true" : ""}" data-val="true">ДҰРЫС</button>
        <button class="tf-btn ${userChoice === false ? "selected-false" : ""}" data-val="false">ДҰРЫС ЕМЕС</button>
        <input type="text" class="reason-input" value="${escapeHtml(savedReason)}" placeholder="Өз негіздемеңіз (міндетті емес)..." />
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
    <button class="btn primary">${isRevealed ? "Жауаптарды жасыру" : "Барлық жауапты көрсету"}</button>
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
        <td data-label="Қадам"><strong>#${r.num}</strong></td>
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
    sum.innerHTML = `<strong>Түсіндірме:</strong>\n${escapeHtml(q.summary)}`;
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
    <strong>4 тест-сценарий (32 ұ) + Қорғау (12 ұ):</strong>
    <div style="display:flex; gap:8px; flex-wrap:wrap;">
      <button class="btn warn" data-act="trap">${isTrap ? "Кеңесті жасыру" : "Жасырын қате / Идея"}</button>
      <button class="btn primary" data-act="reveal">${isRevealed ? "Үлгі жауапты жасыру" : "Үлгі жауаптарды көру"}</button>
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
    trap.innerHTML = `<strong>Басты түйін / Жасырын қате:</strong><br/>${escapeHtml(q.bug_note || "")}`;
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
      <td data-label="Сценарий"><strong>#${sc.num}</strong></td>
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
  `;
  }).join("");

  wrap.innerHTML = `
    <table class="exam-table">
      <thead>
        <tr>
          <th>№</th>
          <th>Кіріс мәні / Бастапқы шарт</th>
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
    def.innerHTML = `<strong>Емтихан алушыға қорғау (12 ұпай):</strong>\n${escapeHtml(q.defense)}`;
    card.appendChild(def);
  }

  return card;
}

function refreshCurrentQuestion(q) {
  if (state.mobileTab === "bank" || state.mobileTab === "catalog") {
    const pane = document.getElementById("questionDetail");
    const scrollWrap = document.getElementById("detailPane");
    const scrollY = scrollWrap ? scrollWrap.scrollTop : window.scrollY;
    pane.innerHTML = "";
    pane.appendChild(buildQuestionCard(q));
    if (scrollWrap && window.innerWidth > 920) scrollWrap.scrollTop = scrollY;
  } else {
    renderExamTicket();
  }
}

function updateStatus(qid, status) {
  if (status === "none") delete state.progress.statuses[qid];
  else state.progress.statuses[qid] = status;
  saveLocalProgress(state.progress);
  updateOverallProgress();
  applyFilters();
  const q = state.questions.find(x => x.id === qid);
  if (q) refreshCurrentQuestion(q);
}

function toggleFav(qid) {
  const favs = new Set(state.progress.favorites || []);
  if (favs.has(qid)) favs.delete(qid);
  else favs.add(qid);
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

function generateExamTicket() {
  const sozh = document.getElementById("examSozh").value;
  const subject = document.getElementById("examSubject").value;

  const filtered = state.questions.filter(q =>
    (sozh === "all" || q.sozh === sozh) && (subject === "all" || q.subject === subject)
  );
  const ticket = [];
  for (const lvl of ["К", "Ф", "С"]) {
    const pool = filtered.filter(q => q.level === lvl);
    if (pool.length > 0) ticket.push(pool[Math.floor(Math.random() * pool.length)]);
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
  state.examTicket.forEach(q => container.appendChild(buildQuestionCard(q)));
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
      <h3 style="margin:8px 0 10px;font-size:1rem;">${escapeHtml(sec.title)}</h3>
      <ul style="padding-left:18px; margin:0; display:flex; flex-direction:column; gap:7px; font-size:0.87rem;">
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
