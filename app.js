const navItems = document.querySelectorAll(".nav-item");
const pages = document.querySelectorAll(".page");

navItems.forEach(btn => {
  btn.addEventListener("click", () => {
    navItems.forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
    const target = btn.dataset.page;
    pages.forEach(p => p.classList.toggle("hidden", p.id !== `page-${target}`));
    if (target === "dashboard") loadDashboard();
    if (target === "configure") loadConfig();
    if (target === "logs") loadLogs();
  });
});

function setLastScan() {
  document.getElementById("last-scan").textContent =
    "Last scan: " + new Date().toLocaleString();
}

// ---------------- Dashboard ----------------
async function loadDashboard() {
  const res = await fetch("/api/scan");
  const data = await res.json();
  setLastScan();

  document.getElementById("m-total").textContent = data.summary.total;
  document.getElementById("m-installed").textContent = data.summary.installed;
  document.getElementById("m-missing").textContent = data.summary.missing;

  const container = document.getElementById("dash-cards");
  container.innerHTML = "";
  Object.entries(data.tools).forEach(([name, info]) => {
    const cls = info.found ? "installed" : "missing";
    const badge = info.found ? "Installed" : "Not Installed";
    const div = document.createElement("div");
    div.className = `tool-card ${cls}`;
    div.innerHTML = `
      <div>
        <b>${name}</b><br/>
        <small>Version: ${info.version || "Unknown"} &nbsp;|&nbsp; Path: ${info.path || "-"}</small>
      </div>
      <span class="badge ${cls}">${badge}</span>`;
    container.appendChild(div);
  });
}
document.getElementById("refresh-dash").addEventListener("click", loadDashboard);

// ---------------- Tool Detection ----------------
document.getElementById("run-detection").addEventListener("click", async () => {
  const sel = [...document.getElementById("detect-tools").selectedOptions].map(o => o.value);
  const qs = sel.length ? `?tools=${sel.join(",")}` : "";
  const res = await fetch(`/api/scan${qs}`);
  const data = await res.json();
  setLastScan();

  const tbody = document.querySelector("#detect-table tbody");
  tbody.innerHTML = "";
  const missing = [];
  Object.entries(data.tools).forEach(([name, info]) => {
    const tr = document.createElement("tr");
    tr.className = info.found ? "installed" : "missing";
    tr.innerHTML = `<td>${name}</td><td>${info.status}</td><td>${info.version || "Unknown"}</td><td>${info.path || "-"}</td><td>${info.checked_at}</td>`;
    tbody.appendChild(tr);
    if (!info.found) missing.push(name);
  });

  const suggBox = document.getElementById("detect-suggestions");
  suggBox.innerHTML = "";
  if (missing.length) {
    const h = document.createElement("h3");
    h.textContent = "Suggested Installation Commands";
    suggBox.appendChild(h);
    for (const tool of missing) {
      const r = await fetch(`/api/suggest?tool=${tool}`);
      const s = await r.json();
      const p = document.createElement("div");
      p.className = "cmd-box";
      p.textContent = `${tool} -> ${s.command}`;
      p.style.marginBottom = "6px";
      suggBox.appendChild(p);
    }
  }
});

// ---------------- Installation ----------------
document.getElementById("run-install").addEventListener("click", async () => {
  const sel = [...document.getElementById("install-tools").selectedOptions].map(o => o.value);
  const dryRun = document.getElementById("dry-run").checked;
  if (!sel.length) return;

  const res = await fetch("/api/install", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ tools: sel, dry_run: dryRun }),
  });
  const data = await res.json();

  const box = document.getElementById("install-results");
  box.innerHTML = "";
  Object.entries(data.results).forEach(([tool, r]) => {
    const div = document.createElement("div");
    div.className = "install-block";
    if (r.success === null) {
      div.innerHTML = `<div class="status">${tool} — dry run command</div><div class="cmd-box">${r.output}</div>`;
    } else if (r.success) {
      div.innerHTML = `<div class="status success">${tool}: Installation completed</div><pre>${r.output || "(no output)"}</pre>`;
    } else {
      div.innerHTML = `<div class="status failed">${tool}: Installation failed or unsupported</div><pre>${r.output || "(no output)"}</pre>`;
    }
    box.appendChild(div);
  });
});

// ---------------- Configure ----------------
async function loadConfig() {
  const res = await fetch("/api/configure");
  const data = await res.json();
  document.getElementById("cfg-current").textContent =
    Object.keys(data).length ? JSON.stringify(data, null, 2) : "(no configuration saved yet)";
}

document.getElementById("save-config").addEventListener("click", async () => {
  const tool = document.getElementById("cfg-tool").value;
  const path = document.getElementById("cfg-path").value;
  if (!path) { alert("Please provide a path."); return; }

  await fetch("/api/configure", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ tool, path }),
  });
  loadConfig();
});

// ---------------- Reports ----------------
document.getElementById("gen-report").addEventListener("click", async () => {
  const res = await fetch("/api/report", { method: "POST" });
  const data = await res.json();
  document.getElementById("report-content").textContent = data.content;
  document.getElementById("download-report").style.display = "inline";
});

// ---------------- Logs ----------------
async function loadLogs() {
  const n = document.getElementById("log-lines").value || 100;
  const res = await fetch(`/api/logs?lines=${n}`);
  const data = await res.json();
  document.getElementById("log-content").textContent =
    data.lines.length ? data.lines.join("\n") : "(log is empty)";
}
document.getElementById("refresh-logs").addEventListener("click", loadLogs);
document.getElementById("clear-logs").addEventListener("click", async () => {
  await fetch("/api/logs/clear", { method: "POST" });
  loadLogs();
});

// initial page
loadDashboard();
