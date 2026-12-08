/* A copy button on every command block. It copies what you would type: the
   dimmed prompt, comments and output stay behind. */
(function () {
  if (!navigator.clipboard) return;
  var COPY = '<rect width="14" height="14" x="8" y="8" rx="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>';
  var DONE = '<path d="M20 6 9 17l-5-5"/>';
  function text(block) {
    var copy = block.cloneNode(true);
    copy.querySelectorAll('.dim').forEach(function (d) { d.remove(); });
    return copy.textContent.replace(/[ \t]+$/gm, '').replace(/\n{3,}/g, '\n\n').trim();
  }
  function face(button, icon, label) {
    button.innerHTML = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">' + icon + '</svg>';
    button.setAttribute('aria-label', label);
    button.title = label;
  }
  document.querySelectorAll('pre, .install code').forEach(function (block) {
    var button = document.createElement('button'), timer;
    button.type = 'button';
    button.className = 'copy';
    face(button, COPY, 'Copy');
    button.addEventListener('click', function () {
      navigator.clipboard.writeText(text(block)).then(function () {
        face(button, DONE, 'Copied');
      }, function () {
        face(button, COPY, 'Copy failed');
      }).then(function () {
        clearTimeout(timer);
        timer = setTimeout(face, 1600, button, COPY, 'Copy');
      });
    });
    var box = block.parentNode;
    if (block.tagName === 'PRE') {
      box = document.createElement('div');
      box.className = 'copybox';
      block.replaceWith(box);
      box.append(block);
    }
    box.append(button);
  });
})();
