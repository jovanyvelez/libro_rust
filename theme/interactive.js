/*
 * Capa interactiva de la edición española de The Rust Programming Language.
 *
 * Filosofía:
 * - La edición clásica funciona sin JavaScript.
 * - El modo interactivo es opcional y se recuerda en localStorage.
 * - Los cuestionarios y visualizaciones son estáticos: no hay servicios,
 *   telemetría ni ejecución remota de código.
 * - El progreso se guarda únicamente en el navegador del lector.
 */
(function () {
  'use strict';

  const STORAGE_KEY = 'trpl-es-progress-v1';
  const MODE_KEY = 'trpl-es-interactive-v1';
  const PILOT = {
    chapters: [
      { id: 'como-funciona-la-compilacion', path: 'como-funciona-la-compilacion.html', title: 'De los lenguajes interpretados a Rust' },
      { id: 'ch03-01', path: 'ch03-01-variables-and-mutability.html', title: 'Variables y mutabilidad' },
      { id: 'ch03-02', path: 'ch03-02-data-types.html', title: 'Tipos de datos' },
      { id: 'ch03-03', path: 'ch03-03-how-functions-work.html', title: 'Funciones' },
      { id: 'ch03-05', path: 'ch03-05-control-flow.html', title: 'Flujo de control' },
      { id: 'ch04-00', path: 'ch04-00-understanding-ownership.html', title: 'Comprender la propiedad' },
      { id: 'ch04-01', path: 'ch04-01-what-is-ownership.html', title: '¿Qué es la propiedad?' },
      { id: 'ch04-02', path: 'ch04-02-references-and-borrowing.html', title: 'Referencias y préstamos' },
      { id: 'ch04-03', path: 'ch04-03-slices.html', title: 'El tipo slice' },
      { id: 'ch10-03', path: 'ch10-03-lifetime-syntax.html', title: 'Validar referencias con tiempos de vida' },
    ],
    quizzes: [
      'ch01-compile-vs-run', 'ch01-source-vs-executable', 'ch01-compile-failure',
      'ch01-runtime-failure', 'ch01-cargo-check-build-run', 'ch01-cargo-check-short',
      'ch01-explain-short', 'ch01-locate-span', 'ch01-logical-error',
      'brown-ch03-01-mut', 'brown-ch03-01-immutable', 'brown-ch03-01-mut-tracing',
      'brown-ch03-01-const-global', 'brown-ch03-01-const-tracing',
      'brown-ch03-01-shadow-tracing', 'brown-ch03-01-shadow-type',
      'brown-ch03-02-i128-max', 'brown-ch03-02-u8-underflow', 'brown-ch03-02-fsize',
      'brown-ch03-02-array-mixed', 'brown-ch03-02-tuple-array',
      'brown-ch03-03-fn-keyword', 'brown-ch03-03-param-type',
      'brown-ch03-03-block-expression', 'brown-ch03-03-block-arg',
      'brown-ch03-05-if-expression', 'brown-ch03-05-if-nonbool',
      'brown-ch03-05-loop-label', 'brown-ch03-05-for-sum',
      'brown-ch04-01-move-tracing', 'brown-ch04-01-if-move', 'brown-ch04-01-ub-multiselect',
      'brown-ch04-02-round-all',
      'brown-ch04-03-str-size', 'brown-ch04-03-as-bytes-mutate',
      'brown-ch10-03-purpose', 'brown-ch10-03-shortest', 'brown-ch10-03-baz-elision',
      'brown-ch10-03-static',
      'ch04-01-stack-heap', 'ch04-01-move', 'ch04-01-copy',
      'ch04-02-borrow-conflict', 'ch04-02-dangling',
      'ch04-03-utf8-boundary', 'ch04-03-slice-borrow',
      'ch10-03-return-origin',
    ],
  };

  let storageAvailable = true;
  let state = loadState();

  function emptyState() {
    return {
      version: 1,
      completedChapters: {},
      quizzes: {},
      lastPath: null,
      lastTitle: null,
      updatedAt: null,
    };
  }

  function loadState() {
    try {
      const raw = window.localStorage.getItem(STORAGE_KEY);
      if (!raw) return emptyState();
      const parsed = JSON.parse(raw);
      return {
        ...emptyState(),
        ...parsed,
        completedChapters: parsed.completedChapters || {},
        quizzes: parsed.quizzes || {},
      };
    } catch (error) {
      storageAvailable = false;
      return emptyState();
    }
  }

  function saveState() {
    if (!storageAvailable) return;
    try {
      state.updatedAt = new Date().toISOString();
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch (error) {
      storageAvailable = false;
    }
  }

  function saveMode(enabled) {
    try {
      window.localStorage.setItem(MODE_KEY, enabled ? '1' : '0');
    } catch (error) {
      storageAvailable = false;
    }
  }

  function modeEnabled() {
    return document.documentElement.classList.contains('trpl-interactive');
  }

  function hasInteractiveLayer() {
    return Boolean(document.querySelector('.interactive-only'));
  }

  function currentChapterId() {
    const layer = document.querySelector('.interactive-only[data-chapter-id]');
    return layer ? layer.getAttribute('data-chapter-id') : null;
  }

  function pageTitle() {
    return document.title.split(' - ')[0].trim();
  }

  function make(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function addToggle() {
    const rightButtons = document.querySelector('.right-buttons');
    if (!rightButtons || document.getElementById('trpl-interactive-toggle')) return;

    const button = make('button', 'icon-button trpl-toggle');
    button.id = 'trpl-interactive-toggle';
    button.type = 'button';
    button.setAttribute('aria-pressed', 'false');
    button.setAttribute('aria-label', 'Activar modo interactivo');
    button.title = 'Activar modo interactivo';
    button.appendChild(make('span', 'trpl-toggle-dot'));
    button.appendChild(make('span', 'trpl-toggle-text', 'Interactivo'));

    button.addEventListener('click', function () {
      setMode(!modeEnabled());
    });

    rightButtons.insertBefore(button, rightButtons.firstChild);
  }

  function addProgressPanel() {
    const sidebar = document.querySelector('#mdbook-sidebar .sidebar-scrollbox');
    if (!sidebar || document.getElementById('trpl-progress-panel')) return;

    const panel = make('section', 'trpl-progress');
    panel.id = 'trpl-progress-panel';
    panel.hidden = true;
    panel.setAttribute('aria-labelledby', 'trpl-progress-title');
    panel.innerHTML = [
      '<p class="trpl-progress-title" id="trpl-progress-title">Tu progreso</p>',
      '<p class="trpl-progress-summary" id="trpl-progress-chapters"></p>',
      '<div class="trpl-progress-bar" role="progressbar" aria-label="Progreso de la edición interactiva" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><span></span></div>',
      '<p class="trpl-progress-summary" id="trpl-progress-quizzes"></p>',
      '<p><a id="trpl-progress-continue" href="#">Continuar donde lo dejaste</a></p>',
      '<div class="trpl-progress-actions">',
      '  <button type="button" id="trpl-progress-export">Exportar</button>',
      '  <button type="button" id="trpl-progress-reset">Restablecer</button>',
      '</div>',
      '<p class="trpl-progress-note">El progreso se guarda solo en este navegador. Completar una sección no equivale a dominar sus conceptos.</p>',
    ].join('');
    sidebar.prepend(panel);

    panel.querySelector('#trpl-progress-reset').addEventListener('click', function () {
      if (window.confirm('¿Restablecer todo el progreso guardado en este navegador?')) {
        state = emptyState();
        saveState();
        window.location.reload();
      }
    });

    panel.querySelector('#trpl-progress-export').addEventListener('click', function () {
      const payload = {
        ...state,
        exportedAt: new Date().toISOString(),
        note: 'Progreso local de la edición interactiva; no contiene datos personales.',
      };
      const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
      const url = URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = url;
      link.download = 'progreso-rust-es.json';
      document.body.appendChild(link);
      link.click();
      link.remove();
      URL.revokeObjectURL(url);
    });

    if (!storageAvailable) {
      const note = panel.querySelector('.trpl-progress-note');
      note.textContent = 'Tu navegador bloquea el almacenamiento local; el progreso no se guardará.';
    }
  }

  function setMode(enabled) {
    const html = document.documentElement;
    html.classList.toggle('trpl-interactive', enabled);
    saveMode(enabled);

    const toggle = document.getElementById('trpl-interactive-toggle');
    if (toggle) {
      toggle.setAttribute('aria-controls', 'trpl-progress-panel');
      toggle.setAttribute('aria-pressed', enabled ? 'true' : 'false');
      toggle.setAttribute('aria-label', enabled ? 'Desactivar modo interactivo' : 'Activar modo interactivo');
      toggle.title = enabled ? 'Desactivar modo interactivo' : 'Activar modo interactivo';
    }

    const panel = document.getElementById('trpl-progress-panel');
    if (panel) panel.hidden = !enabled;
    if (enabled) recordVisit();
    updateProgress();
  }

  function recordVisit() {
    if (!hasInteractiveLayer() || !modeEnabled()) return;
    state.lastPath = window.location.pathname + window.location.hash;
    state.lastTitle = pageTitle();
    saveState();
  }

  function updateProgress() {
    const chapterCount = PILOT.chapters.length;
    const quizCount = PILOT.quizzes.length;
    const completed = PILOT.chapters.filter(function (chapter) {
      return Boolean(state.completedChapters[chapter.id]);
    }).length;
    const correct = PILOT.quizzes.filter(function (quiz) {
      return Boolean(state.quizzes[quiz] && state.quizzes[quiz].correct);
    }).length;

    const panel = document.getElementById('trpl-progress-panel');
    if (!panel) return;

    panel.querySelector('#trpl-progress-chapters').textContent =
      completed + ' de ' + chapterCount + ' secciones marcadas como completadas.';
    panel.querySelector('#trpl-progress-quizzes').textContent =
      correct + ' de ' + quizCount + ' actividades respondidas correctamente.';

    const total = chapterCount + quizCount;
    const percent = total === 0 ? 0 : Math.round(((completed + correct) / total) * 100);
    const bar = panel.querySelector('.trpl-progress-bar');
    bar.setAttribute('aria-valuenow', String(percent));
    bar.querySelector('span').style.width = percent + '%';

    const continueLink = panel.querySelector('#trpl-progress-continue');
    if (state.lastPath) {
      continueLink.href = state.lastPath;
      const here = window.location.pathname === state.lastPath.split('#')[0];
      continueLink.textContent = here
        ? 'Estás en la última sección visitada'
        : 'Continuar: ' + (state.lastTitle || 'última sección visitada');
    } else {
      continueLink.href = (window.path_to_root || '') + 'ch04-00-understanding-ownership.html';
      continueLink.textContent = 'Empezar por la propiedad';
    }

    document.querySelectorAll('[data-complete-chapter]').forEach(function (button) {
      const id = button.getAttribute('data-complete-chapter');
      const done = Boolean(state.completedChapters[id]);
      button.setAttribute('aria-pressed', done ? 'true' : 'false');
      button.textContent = done ? 'Sección completada ✓' : 'Marcar sección como completada';
    });
  }

  function initCompleteButtons() {
    document.querySelectorAll('[data-complete-chapter]').forEach(function (button) {
      button.addEventListener('click', function () {
        const id = button.getAttribute('data-complete-chapter');
        state.completedChapters[id] = !state.completedChapters[id];
        saveState();
        updateProgress();
      });
    });
  }

  function initQuizzes() {
    document.querySelectorAll('.trpl-quiz').forEach(function (quiz) {
      const quizId = quiz.getAttribute('data-quiz-id');
      if (!quizId) return;
      const type = quiz.getAttribute('data-quiz-type') || 'multiple';
      const check = quiz.querySelector('.trpl-quiz-check');
      const retry = quiz.querySelector('.trpl-quiz-retry');
      const feedback = quiz.querySelector('.trpl-quiz-feedback');
      const history = quiz.querySelector('.trpl-quiz-history');
      const inputs = Array.from(quiz.querySelectorAll('input[type="radio"], input[type="checkbox"]'));
      const shortInput = quiz.querySelector('.trpl-short-input');
      const traceStdout = quiz.querySelector('.trpl-tracing-stdout');
      const traceLine = quiz.querySelector('.trpl-tracing-line');

      if (!check || !retry || !feedback) return;
      if (type === 'short' ? !shortInput : type === 'tracing' ? inputs.length === 0 : inputs.length === 0) return;

      if (history && state.quizzes[quizId] && state.quizzes[quizId].correct) {
        history.hidden = false;
      }

      function normalize(value) {
        return String(value || '').trim().replace(/\s+/g, ' ');
      }

      function normalizeOutput(value) {
        const lines = String(value || '')
          .replace(/\r\n?/g, '\n')
          .split('\n')
          .map(function (line) { return line.replace(/\s+$/, ''); });
        while (lines.length && lines[0].trim() === '') lines.shift();
        while (lines.length && lines[lines.length - 1].trim() === '') lines.pop();
        return lines.join('\n');
      }

      function expectedAnswers() {
        return (quiz.getAttribute('data-answers') || quiz.getAttribute('data-answer') || '')
          .split('|')
          .map(normalize)
          .filter(Boolean);
      }

      function selectedOption() {
        return inputs.find(function (input) { return input.checked; });
      }

      function evaluate() {
        if (type === 'short') {
          const value = normalize(shortInput.value);
          const expected = expectedAnswers();
          return {
            correct: value !== '' && expected.includes(value),
            missing: value === '',
            correctText: expected.join(' · '),
            optionFeedback: shortInput.getAttribute('data-feedback'),
          };
        }
        if (type === 'tracing') {
          const compileInput = selectedOption();
          if (!compileInput) return { missing: true };
          const expectedCompile = quiz.getAttribute('data-expected-compile') === 'true';
          let correct = compileInput.value === (expectedCompile ? 'compila' : 'no-compila');
          let expectedText = expectedCompile ? 'Compila.' : 'No compila.';
          if (correct && expectedCompile && traceStdout) {
            correct = normalizeOutput(traceStdout.value) === normalizeOutput(quiz.getAttribute('data-expected-stdout'));
            if (!correct) expectedText += ' Salida: «' + (quiz.getAttribute('data-expected-stdout') || '') + '».';
          }
          if (correct && !expectedCompile && traceLine) {
            correct = normalize(traceLine.value) === normalize(quiz.getAttribute('data-expected-line'));
            if (!correct) expectedText += ' Línea: ' + (quiz.getAttribute('data-expected-line') || '') + '.';
          }
          return { correct, correctText: expectedText, optionFeedback: compileInput.getAttribute('data-feedback') };
        }
        const selected = inputs.filter(function (input) { return input.checked; });
        if (selected.length === 0) return { missing: true };
        const correctInputs = inputs.filter(function (input) {
          return input.getAttribute('data-correct') === 'true';
        });
        const correct = selected.length === correctInputs.length && selected.every(function (input) {
          return correctInputs.includes(input);
        });
        return {
          correct,
          correctText: correctInputs.map(function (input) {
            const label = input.closest('label');
            return label && label.querySelector('.trpl-option-text')
              ? label.querySelector('.trpl-option-text').textContent.trim()
              : '';
          }).filter(Boolean).join(' · '),
          optionFeedback: selected.map(function (input) {
            return input.getAttribute('data-feedback');
          }).filter(Boolean),
        };
      }

      function setDisabled(disabled) {
        inputs.forEach(function (input) { input.disabled = disabled; });
        [shortInput, traceStdout, traceLine].forEach(function (field) {
          if (field) field.disabled = disabled;
        });
      }

      function syncTracingFields() {
        const compile = selectedOption();
        const compiles = compile && compile.value === 'compila';
        const stdoutField = quiz.querySelector('.trpl-tracing-compiles');
        const lineField = quiz.querySelector('.trpl-tracing-error');
        if (stdoutField) stdoutField.hidden = !compiles;
        if (lineField) lineField.hidden = compiles || !compile;
      }

      if (type === 'tracing') {
        inputs.forEach(function (input) { input.addEventListener('change', syncTracingFields); });
        syncTracingFields();
      }

      check.addEventListener('click', function () {
        const result = evaluate();
        if (result.missing) {
          feedback.hidden = false;
          feedback.className = 'trpl-quiz-feedback is-incorrect';
          feedback.textContent = type === 'short'
            ? 'Escribe una respuesta antes de comprobar.'
            : 'Selecciona una opción antes de comprobar.';
          feedback.focus();
          return;
        }

        quiz.querySelectorAll('.trpl-option').forEach(function (label) {
          label.classList.remove('is-correct', 'is-incorrect');
        });
        if (type === 'multiple') {
          const correctInputs = inputs.filter(function (input) {
            return input.getAttribute('data-correct') === 'true';
          });
          inputs.forEach(function (input) {
            const label = input.closest('label');
            if (!label) return;
            if (correctInputs.includes(input)) label.classList.add('is-correct');
            else if (input.checked) label.classList.add('is-incorrect');
          });
        }

        feedback.hidden = false;
        feedback.className = 'trpl-quiz-feedback ' + (result.correct ? 'is-correct' : 'is-incorrect');
        feedback.innerHTML = '';

        const message = make('p', 'trpl-quiz-result ' + (result.correct ? 'is-correct' : 'is-incorrect'), result.correct ? 'Correcto.' : 'Aún no.');
        feedback.appendChild(message);

        const details = Array.isArray(result.optionFeedback)
          ? result.optionFeedback
          : (result.optionFeedback ? [result.optionFeedback] : []);
        if (details.length === 1) {
          const detail = make('p');
          detail.textContent = details[0];
          feedback.appendChild(detail);
        } else if (details.length > 1) {
          const list = make('ul', 'trpl-quiz-feedback-list');
          details.forEach(function (text) {
            list.appendChild(make('li', null, text));
          });
          feedback.appendChild(list);
        }

        const explanation = quiz.getAttribute('data-explanation');
        if (explanation) {
          const why = make('p');
          why.textContent = explanation;
          feedback.appendChild(why);
        }

        if (!result.correct) {
          const answer = make('p');
          answer.textContent = 'La respuesta correcta es: ' + result.correctText;
          feedback.appendChild(answer);
        }

        const reference = quiz.querySelector('.trpl-quiz-reference');
        if (reference) {
          const review = make('p');
          review.className = 'trpl-quiz-review-hint';
          review.textContent = 'Puedes repasar el apartado enlazado más abajo.';
          feedback.appendChild(review);
        }

        feedback.focus();
        check.disabled = true;
        setDisabled(true);
        retry.hidden = false;

        const previous = state.quizzes[quizId] || { attempts: 0, correct: false };
        state.quizzes[quizId] = {
          attempts: previous.attempts + 1,
          correct: previous.correct || result.correct,
          updatedAt: new Date().toISOString(),
        };
        saveState();
        updateProgress();

        if (history && state.quizzes[quizId].correct) history.hidden = false;
      });

      retry.addEventListener('click', function () {
        inputs.forEach(function (input) { input.checked = false; });
        if (shortInput) shortInput.value = '';
        if (traceStdout) traceStdout.value = '';
        if (traceLine) traceLine.value = '';
        quiz.querySelectorAll('.trpl-option').forEach(function (label) {
          label.classList.remove('is-correct', 'is-incorrect');
        });
        feedback.hidden = true;
        feedback.textContent = '';
        retry.hidden = true;
        check.disabled = false;
        setDisabled(false);
        syncTracingFields();
        if (shortInput) shortInput.focus();
        else if (type === 'tracing') {
          const first = quiz.querySelector('input[type="radio"]');
          if (first) first.focus();
        } else if (inputs[0]) inputs[0].focus();
      });
    });
  }

  function initVisualizations() {
    document.querySelectorAll('.trpl-viz').forEach(function (viz) {
      const steps = Array.from(viz.querySelectorAll('.trpl-viz-step'));
      if (steps.length === 0) return;
      const prev = viz.querySelector('[data-viz-prev]');
      const next = viz.querySelector('[data-viz-next]');
      const status = viz.querySelector('.trpl-viz-status');
      let index = 0;

      function show(nextIndex) {
        index = Math.max(0, Math.min(steps.length - 1, nextIndex));
        steps.forEach(function (step, stepIndex) {
          step.hidden = stepIndex !== index;
        });
        if (status) status.textContent = 'Paso ' + (index + 1) + ' de ' + steps.length;
        if (prev) prev.disabled = index === 0;
        if (next) next.disabled = index === steps.length - 1;
      }

      if (prev) prev.addEventListener('click', function () { show(index - 1); });
      if (next) next.addEventListener('click', function () { show(index + 1); });
      show(0);
    });
  }

  function init() {
    let savedMode = false;
    try {
      savedMode = window.localStorage.getItem(MODE_KEY) === '1';
    } catch (error) {
      storageAvailable = false;
    }
    const url = new URL(window.location.href);
    if (url.searchParams.get('modo') === 'interactivo') {
      savedMode = true;
      saveMode(true);
      url.searchParams.delete('modo');
      window.history.replaceState(null, '', url);
    }

    // El parámetro ?modo=interactivo debe persistir incluso si esta página no
    // tiene actividades, para que el modo esté activo al llegar al capítulo 3.
    if (!hasInteractiveLayer()) return;

    addToggle();
    addProgressPanel();
    initQuizzes();
    initVisualizations();
    initCompleteButtons();
    setMode(savedMode);
    if (savedMode && url.hash) {
      const target = document.getElementById(url.hash.slice(1));
      if (target?.closest('.interactive-only')) target.scrollIntoView();
    }
    window.addEventListener('hashchange', function () {
      recordVisit();
      updateProgress();
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init, { once: true });
  } else {
    init();
  }
})();
