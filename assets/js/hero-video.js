// Hero video playback toggle and prefers-reduced-motion handling.
(function () {
  function initHeroVideo(video, button, mediaQuery) {
    if (!video || !button) return null;

    var mql = mediaQuery !== undefined
      ? mediaQuery
      : (typeof window !== 'undefined' && typeof window.matchMedia === 'function'
          ? window.matchMedia('(prefers-reduced-motion: reduce)')
          : null);
    var userPaused = false;

    function syncState() {
      button.setAttribute('aria-pressed', String(Boolean(video.paused)));
    }

    function tryPlay() {
      var result;
      try {
        result = video.play();
      } catch (e) {
        button.setAttribute('aria-pressed', 'true');
        return;
      }
      if (result && typeof result.then === 'function') {
        result.then(syncState, function () {
          if (!video.paused && typeof video.pause === 'function') video.pause();
          button.setAttribute('aria-pressed', 'true');
        });
      } else {
        syncState();
      }
    }

    function onClick() {
      if (video.paused) {
        userPaused = false;
        tryPlay();
      } else {
        userPaused = true;
        video.pause();
        syncState();
      }
    }

    function onMotionChange(e) {
      if (e.matches) {
        video.pause();
        syncState();
      } else if (!userPaused) {
        tryPlay();
      }
    }

    button.addEventListener('click', onClick);
    video.addEventListener('play', syncState);
    video.addEventListener('pause', syncState);

    if (mql) {
      if (typeof mql.addEventListener === 'function') {
        mql.addEventListener('change', onMotionChange);
      } else if (typeof mql.addListener === 'function') {
        mql.addListener(onMotionChange);
      }
    }

    if (mql && mql.matches) {
      if (!video.paused) video.pause();
      button.setAttribute('aria-pressed', 'true');
    } else {
      tryPlay();
    }

    return { syncState: syncState };
  }

  var api = { initHeroVideo: initHeroVideo };
  if (typeof module !== 'undefined') { module.exports = api; return; }

  function wire() {
    var video = document.getElementById('hero-video');
    var button = document.querySelector('.hero-video-toggle');
    initHeroVideo(video, button);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', wire);
  } else {
    wire();
  }
})();
