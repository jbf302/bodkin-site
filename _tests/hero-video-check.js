// Run: node _tests/hero-video-check.js   (Jekyll skips folders starting with _ that aren't collections)
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const { initHeroVideo } = require('../assets/js/hero-video.js');

function makeEmitter() {
  const listeners = {};
  return {
    addEventListener(type, fn) {
      (listeners[type] = listeners[type] || []).push(fn);
    },
    emit(type, event) {
      (listeners[type] || []).forEach((fn) => fn(event));
    },
  };
}

function makeVideo({ rejectPlay = false } = {}) {
  const emitter = makeEmitter();
  const video = {
    paused: true,
    playCalls: 0,
    pauseCalls: 0,
    addEventListener: emitter.addEventListener,
    emit: emitter.emit,
    play() {
      video.playCalls += 1;
      if (rejectPlay) {
        return Promise.reject(new Error('Autoplay blocked'));
      }
      video.paused = false;
      emitter.emit('play');
      return Promise.resolve();
    },
    pause() {
      video.pauseCalls += 1;
      video.paused = true;
      emitter.emit('pause');
    },
  };
  return video;
}

function makeButton() {
  const emitter = makeEmitter();
  const attrs = { 'aria-pressed': 'false' };
  return {
    addEventListener: emitter.addEventListener,
    click() {
      emitter.emit('click');
    },
    setAttribute(name, value) {
      attrs[name] = String(value);
    },
    getAttribute(name) {
      return attrs[name];
    },
  };
}

function makeMediaQuery(matches) {
  const emitter = makeEmitter();
  const mql = {
    matches,
    addEventListener: emitter.addEventListener,
    setMatches(next) {
      mql.matches = next;
      emitter.emit('change', { matches: next });
    },
  };
  return mql;
}

async function run() {
  // 1. Default motion preference: auto-plays on load and sets aria-pressed="false".
  {
    const video = makeVideo();
    const button = makeButton();
    const mql = makeMediaQuery(false);
    initHeroVideo(video, button, mql);
    await Promise.resolve();
    assert.strictEqual(video.playCalls, 1);
    assert.strictEqual(video.paused, false);
    assert.strictEqual(button.getAttribute('aria-pressed'), 'false');

    // Click pauses video and sets aria-pressed="true".
    button.click();
    assert.strictEqual(video.paused, true);
    assert.strictEqual(button.getAttribute('aria-pressed'), 'true');

    // Click resumes video and sets aria-pressed="false".
    button.click();
    await Promise.resolve();
    assert.strictEqual(video.paused, false);
    assert.strictEqual(button.getAttribute('aria-pressed'), 'false');
  }

  // 2. Reduced motion active: stays paused on poster frame and sets aria-pressed="true".
  {
    const video = makeVideo();
    const button = makeButton();
    const mql = makeMediaQuery(true);
    initHeroVideo(video, button, mql);
    await Promise.resolve();
    assert.strictEqual(video.playCalls, 0);
    assert.strictEqual(video.paused, true);
    assert.strictEqual(button.getAttribute('aria-pressed'), 'true');

    // User can still explicitly start playback via the button.
    button.click();
    await Promise.resolve();
    assert.strictEqual(video.playCalls, 1);
    assert.strictEqual(video.paused, false);
    assert.strictEqual(button.getAttribute('aria-pressed'), 'false');
  }

  // 3. Rejected video.play() promise sets aria-pressed="true" cleanly.
  {
    const video = makeVideo({ rejectPlay: true });
    const button = makeButton();
    const mql = makeMediaQuery(false);
    initHeroVideo(video, button, mql);
    await new Promise((resolve) => setImmediate(resolve));
    assert.strictEqual(video.playCalls, 1);
    assert.strictEqual(video.paused, true);
    assert.strictEqual(button.getAttribute('aria-pressed'), 'true');
  }

  // 4. MediaQueryList change events pause when reduced motion turns on,
  //    and respect manual pause when reduced motion turns off.
  {
    const video = makeVideo();
    const button = makeButton();
    const mql = makeMediaQuery(false);
    initHeroVideo(video, button, mql);
    await Promise.resolve();
    assert.strictEqual(video.paused, false);

    mql.setMatches(true);
    assert.strictEqual(video.paused, true);
    assert.strictEqual(button.getAttribute('aria-pressed'), 'true');

    mql.setMatches(false);
    await Promise.resolve();
    assert.strictEqual(video.paused, false);
    assert.strictEqual(button.getAttribute('aria-pressed'), 'false');

    // Manual pause should stay paused across reduced-motion changes.
    button.click();
    assert.strictEqual(video.paused, true);
    mql.setMatches(true);
    mql.setMatches(false);
    await Promise.resolve();
    assert.strictEqual(video.paused, true);
    assert.strictEqual(button.getAttribute('aria-pressed'), 'true');
  }

  // 5. External play/pause events keep aria-pressed synced.
  {
    const video = makeVideo();
    const button = makeButton();
    const mql = makeMediaQuery(false);
    initHeroVideo(video, button, mql);
    await Promise.resolve();

    video.paused = true;
    video.emit('pause');
    assert.strictEqual(button.getAttribute('aria-pressed'), 'true');

    video.paused = false;
    video.emit('play');
    assert.strictEqual(button.getAttribute('aria-pressed'), 'false');
  }

  // 6. Verify homepage markup invariants in index.md.
  {
    const indexMd = fs.readFileSync(path.join(__dirname, '..', 'index.md'), 'utf8');
    assert.match(indexMd, /<div class="hero-media">/);
    assert.match(indexMd, /<video\s[^>]*id="hero-video"/);
    assert.doesNotMatch(indexMd, /<video\s[^>]*\bautoplay\b/);
    assert.match(
      indexMd,
      /<button type="button" class="hero-video-toggle" aria-controls="hero-video" aria-pressed="false">/
    );
    assert.match(indexMd, /<svg[^>]*aria-hidden="true"/);
    assert.match(indexMd, /<span>Pause video<\/span>/);
    assert.match(indexMd, /hero-video\.js['"][^>]*defer/);
  }

  console.log('hero-video ok');
}

run().catch((err) => {
  console.error(err);
  process.exit(1);
});
