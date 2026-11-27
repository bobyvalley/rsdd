(function () {
  const esc = (str) =>
    String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");

  async function api(url, options) {
    const res = await fetch(url, options);
    const data = await res.json();
    if (!res.ok) {
      throw new Error(data.error || `HTTP ${res.status}`);
    }
    return data;
  }

  document.querySelectorAll(".tab").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".tab, .tab-panel").forEach((el) => el.classList.remove("active"));
      btn.classList.add("active");
      document.getElementById(`tab-${btn.dataset.tab}`).classList.add("active");
    });
  });

  async function loadStatus() {
    const data = await api("/api/status");
    document.getElementById("spec-path").textContent = data.spec_dir;
    document.getElementById("stat-specs").textContent = data.specs.length;
    document.getElementById("stat-changes").textContent = data.changes.length;
    document.getElementById("stat-archive").textContent = data.archive.length;
    document.getElementById("stat-errors").textContent = data.errors.length;

    const s = data.state_summary || {};
    document.getElementById("state-summary").innerHTML =
      `<div>Última actualización: <strong>${esc(s.updated_at || "N/A")}</strong></div>` +
      `<div>Sincronización: <strong>${esc(s.synced_at || "N/A")}</strong></div>` +
      `<div>Fase: <strong>${esc(s.phase || "N/A")}</strong></div>`;

    const chList = document.getElementById("active-changes-list");
    const closeSel = document.getElementById("close-change-select");
    if (!data.changes.length) {
      chList.innerHTML = "<li class='muted'>Ninguno</li>";
      closeSel.innerHTML = "<option value=''>Sin cambios activos</option>";
    } else {
      chList.innerHTML = data.changes
        .map((c) => `<li><code>${esc(c.id)}</code> — ${esc(c.status)}</li>`)
        .join("");
      closeSel.innerHTML = data.changes
        .map((c) => `<option value="${esc(c.id)}">${esc(c.id)} (${esc(c.status)})</option>`)
        .join("");
    }

    const out = document.getElementById("validation-output");
    if (!data.errors.length && !data.warnings.length) {
      out.innerHTML = "<p class='msg-ok'>0 errores, 0 avisos.</p>";
    } else {
      const errs = data.errors.map((e) => `<li class='msg-err'>ERROR: ${esc(e)}</li>`).join("");
      const warns = data.warnings.map((w) => `<li class='msg-warn'>AVISO: ${esc(w)}</li>`).join("");
      out.innerHTML = `<ul class='list'>${errs}${warns}</ul>`;
    }
  }

  async function loadFiles() {
    const files = await api("/api/files");
    const tree = document.getElementById("file-tree");
    const labels = {
      base: "Base",
      specs: "Specs vivas",
      changes: "Cambios activos",
      decisions: "ADRs",
      archive: "Archivo (solo lectura)",
    };
    tree.innerHTML = Object.entries(labels)
      .map(([key, title]) => {
        const items = (files[key] || [])
          .map((p) => `<button class='tree-item' data-path='${esc(p)}'>${esc(p)}</button>`)
          .join("");
        return `<div class='tree-group'>${esc(title)}</div>${items || "<div class='muted'>—</div>"}`;
      })
      .join("");

    tree.querySelectorAll(".tree-item").forEach((btn) => {
      btn.addEventListener("click", () => openFile(btn.dataset.path));
    });
  }

  let activeFile = null;
  async function openFile(relPath) {
    const data = await api(`/api/file?path=${encodeURIComponent(relPath)}`);
    activeFile = data.path;
    document.getElementById("current-file-path").textContent = data.path;
    const editor = document.getElementById("file-editor");
    editor.value = data.content;
    editor.readOnly = Boolean(data.readonly);
    document.getElementById("btn-save-file").disabled = Boolean(data.readonly);
    document.getElementById("readonly-badge").classList.toggle("hidden", !data.readonly);
    document.getElementById("save-status").textContent = "";
  }

  document.getElementById("btn-save-file").addEventListener("click", async () => {
    if (!activeFile) return;
    const status = document.getElementById("save-status");
    try {
      await api("/api/file", {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          path: activeFile,
          content: document.getElementById("file-editor").value,
        }),
      });
      status.innerHTML = "<span class='msg-ok'>Guardado en disco.</span>";
      await loadStatus();
    } catch (err) {
      status.innerHTML = `<span class='msg-err'>${esc(err.message)}</span>`;
    }
  });

  async function updateClassify() {
    const payload = {
      a: Number(document.getElementById("ax-a").value),
      b: Number(document.getElementById("ax-b").value),
      c: Number(document.getElementById("ax-c").value),
      d: Number(document.getElementById("ax-d").value),
      e: Number(document.getElementById("ax-e").value),
    };
    const res = await api("/api/classify", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const ov = res.override ? " (Override B=2/E=2)" : "";
    document.getElementById("classify-banner").textContent =
      `Suma: ${res.total} → Nivel ${res.level}${ov} · Activa: ${res.artifacts.join(", ")}`;
  }

  ["ax-a", "ax-b", "ax-c", "ax-d", "ax-e"].forEach((id) => {
    document.getElementById(id).addEventListener("change", updateClassify);
  });

  document.getElementById("btn-create-change").addEventListener("click", async () => {
    const out = document.getElementById("wizard-result");
    try {
      const res = await api("/api/changes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          slug: document.getElementById("w-slug").value.trim(),
          title: document.getElementById("w-title").value.trim(),
          domains: document.getElementById("w-domains").value.trim(),
          why: document.getElementById("w-why").value.trim(),
          what: document.getElementById("w-what").value.trim(),
          out_of_scope: document.getElementById("w-oos").value.trim(),
          a: Number(document.getElementById("ax-a").value),
          b: Number(document.getElementById("ax-b").value),
          c: Number(document.getElementById("ax-c").value),
          d: Number(document.getElementById("ax-d").value),
          e: Number(document.getElementById("ax-e").value),
          questions: document.getElementById("w-questions").value.trim(),
          scenarios: [
            {
              req: document.getElementById("sc-req").value.trim(),
              name: document.getElementById("sc-name").value.trim(),
              given: document.getElementById("sc-given").value.trim(),
              when: document.getElementById("sc-when").value.trim(),
              then: document.getElementById("sc-then").value.trim(),
            },
          ],
        }),
      });
      out.innerHTML = res.change_id
        ? `<span class='msg-ok'>Creado ${esc(res.change_id)} (Nivel ${res.level}).</span>`
        : `<span class='msg-ok'>${esc(res.message)}</span>`;
      await Promise.all([loadStatus(), loadFiles()]);
    } catch (err) {
      out.innerHTML = `<span class='msg-err'>${esc(err.message)}</span>`;
    }
  });

  document.getElementById("btn-copy-prompt").addEventListener("click", async () => {
    const slug = document.getElementById("w-slug").value.trim() || "nuevo-cambio";
    const prompt =
      `Sigue AGENTS.md y packs/toolkit/prompts/entrevista-cambio.md.\n` +
      `Revisa la propuesta de '${slug}' en spec/changes/, aclara dudas antes de diseñar y no escribas código hasta aprobación humana en Nivel 2+.`;
    if (navigator.clipboard) {
      await navigator.clipboard.writeText(prompt);
    }
    document.getElementById("wizard-result").innerHTML =
      "<span class='msg-ok'>Prompt copiado al portapapeles.</span>";
  });

  document.getElementById("btn-close-check").addEventListener("click", async () => {
    const id = document.getElementById("close-change-select").value;
    const out = document.getElementById("close-check-output");
    if (!id) {
      out.innerHTML = "<p class='muted'>Selecciona un cambio activo.</p>";
      return;
    }
    const res = await api("/api/close-check", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ change_id: id }),
    });
    if (res.ready) {
      out.innerHTML = `<p class='msg-ok'>${esc(id)} está listo para Paso 9 (Unificar).</p>`;
    } else {
      const errs = res.errors.map((e) => `<li class='msg-err'>${esc(e)}</li>`).join("");
      out.innerHTML = `<ul class='list'>${errs}</ul>`;
    }
  });

  document.getElementById("btn-refresh").addEventListener("click", loadStatus);

  Promise.all([loadStatus(), loadFiles(), updateClassify()]).catch((err) => {
    document.getElementById("spec-path").textContent = err.message;
  });
})();
