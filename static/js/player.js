(function () {
  "use strict";

  document.querySelectorAll("[data-next-page]").forEach((el) => {
    el.addEventListener("click", (e) => {
      const href = el.getAttribute("href");
      if (!href || href === "#") e.preventDefault();
    });
  });

  const row = document.querySelector(".cd-row");
  if (!row) return;

  /** @type {Map<number, HTMLAudioElement>} */
  const audios = new Map();

  /**
   * @param {HTMLElement} unit
   * @returns {HTMLAudioElement}
   */
  function audioForUnit(unit) {
    const id = Number(unit.dataset.trackId);
    const src = unit.dataset.audio;
    if (!src || Number.isNaN(id)) {
      throw new Error("Missing track data");
    }
    let a = audios.get(id);
    if (!a) {
      a = new Audio(src);
      a.preload = "auto";
      audios.set(id, a);
    }
    return a;
  }

  /**
   * @param {number | null} exceptId
   */
  function pauseOthers(exceptId) {
    audios.forEach((a, id) => {
      if (id !== exceptId) {
        a.pause();
      }
    });
  }

  /**
   * @param {number} id
   * @param {"playing" | "paused" | "stopped"} mode
   */
  function syncUiForId(id, mode) {
    const unit = row.querySelector(`.cd-unit[data-track-id="${id}"]`);
    if (!unit) return;
    const disc = unit.querySelector("[data-disc]");
    const btn = unit.querySelector("[data-play]");
    const img = btn && btn.querySelector(".btn-play__img");
    const playSrc = btn && btn.getAttribute("data-play-img");
    const pauseSrc = btn && btn.getAttribute("data-pause-img");

    if (disc) {
      if (mode === "playing") {
        disc.classList.add("is-spinning");
        disc.classList.remove("cd-disc--spin-paused");
      } else {
        disc.classList.add("cd-disc--spin-paused");
      }
    }
    if (btn) {
      btn.setAttribute("aria-pressed", mode === "playing" ? "true" : "false");
    }
    if (img && playSrc && pauseSrc) {
      img.src = mode === "playing" ? pauseSrc : playSrc;
    }
  }

  row.querySelectorAll(".cd-unit").forEach((unit) => {
    const id = Number(unit.dataset.trackId);
    const audio = audioForUnit(/** @type {HTMLElement} */ (unit));

    audio.addEventListener("play", () => {
      syncUiForId(id, "playing");
    });
    audio.addEventListener("pause", () => {
      syncUiForId(id, audio.ended ? "stopped" : "paused");
    });
    audio.addEventListener("ended", () => {
      syncUiForId(id, "stopped");
    });
  });

  row.querySelectorAll("[data-play]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const unit = btn.closest(".cd-unit");
      if (!unit) return;
      const id = Number(unit.dataset.trackId);
      const audio = audioForUnit(/** @type {HTMLElement} */ (unit));

      if (!audio.paused) {
        audio.pause();
        return;
      }

      pauseOthers(id);
      audio.play().catch(() => {
        syncUiForId(id, "stopped");
      });
    });
  });
})();
