/*! easy-speech 2.4.0 | MIT License | (c) 2021 Jan Küster | https://github.com/leaonline/easy-speech
 * Cross-browser wrapper for the Web Speech API (speechSynthesis). Vendored unmodified for the Academy Listen player. */
var EasySpeech = (function () {
  'use strict';

  function _iterableToArrayLimit(r, l) {
    var t = null == r ? null : "undefined" != typeof Symbol && r[Symbol.iterator] || r["@@iterator"];
    if (null != t) {
      var e,
        n,
        i,
        u,
        a = [],
        f = !0,
        o = !1;
      try {
        if (i = (t = t.call(r)).next, 0 === l) {
          if (Object(t) !== t) return;
          f = !1;
        } else for (; !(f = (e = i.call(t)).done) && (a.push(e.value), a.length !== l); f = !0);
      } catch (r) {
        o = !0, n = r;
      } finally {
        try {
          if (!f && null != t.return && (u = t.return(), Object(u) !== u)) return;
        } finally {
          if (o) throw n;
        }
      }
      return a;
    }
  }
  function ownKeys(e, r) {
    var t = Object.keys(e);
    if (Object.getOwnPropertySymbols) {
      var o = Object.getOwnPropertySymbols(e);
      r && (o = o.filter(function (r) {
        return Object.getOwnPropertyDescriptor(e, r).enumerable;
      })), t.push.apply(t, o);
    }
    return t;
  }
  function _objectSpread2(e) {
    for (var r = 1; r < arguments.length; r++) {
      var t = null != arguments[r] ? arguments[r] : {};
      r % 2 ? ownKeys(Object(t), !0).forEach(function (r) {
        _defineProperty(e, r, t[r]);
      }) : Object.getOwnPropertyDescriptors ? Object.defineProperties(e, Object.getOwnPropertyDescriptors(t)) : ownKeys(Object(t)).forEach(function (r) {
        Object.defineProperty(e, r, Object.getOwnPropertyDescriptor(t, r));
      });
    }
    return e;
  }
  function _defineProperty(obj, key, value) {
    key = _toPropertyKey(key);
    if (key in obj) {
      Object.defineProperty(obj, key, {
        value: value,
        enumerable: true,
        configurable: true,
        writable: true
      });
    } else {
      obj[key] = value;
    }
    return obj;
  }
  function _objectWithoutPropertiesLoose(source, excluded) {
    if (source == null) return {};
    var target = {};
    var sourceKeys = Object.keys(source);
    var key, i;
    for (i = 0; i < sourceKeys.length; i++) {
      key = sourceKeys[i];
      if (excluded.indexOf(key) >= 0) continue;
      target[key] = source[key];
    }
    return target;
  }
  function _objectWithoutProperties(source, excluded) {
    if (source == null) return {};
    var target = _objectWithoutPropertiesLoose(source, excluded);
    var key, i;
    if (Object.getOwnPropertySymbols) {
      var sourceSymbolKeys = Object.getOwnPropertySymbols(source);
      for (i = 0; i < sourceSymbolKeys.length; i++) {
        key = sourceSymbolKeys[i];
        if (excluded.indexOf(key) >= 0) continue;
        if (!Object.prototype.propertyIsEnumerable.call(source, key)) continue;
        target[key] = source[key];
      }
    }
    return target;
  }
  function _slicedToArray(arr, i) {
    return _arrayWithHoles(arr) || _iterableToArrayLimit(arr, i) || _unsupportedIterableToArray(arr, i) || _nonIterableRest();
  }
  function _arrayWithHoles(arr) {
    if (Array.isArray(arr)) return arr;
  }
  function _unsupportedIterableToArray(o, minLen) {
    if (!o) return;
    if (typeof o === "string") return _arrayLikeToArray(o, minLen);
    var n = Object.prototype.toString.call(o).slice(8, -1);
    if (n === "Object" && o.constructor) n = o.constructor.name;
    if (n === "Map" || n === "Set") return Array.from(o);
    if (n === "Arguments" || /^(?:Ui|I)nt(?:8|16|32)(?:Clamped)?Array$/.test(n)) return _arrayLikeToArray(o, minLen);
  }
  function _arrayLikeToArray(arr, len) {
    if (len == null || len > arr.length) len = arr.length;
    for (var i = 0, arr2 = new Array(len); i < len; i++) arr2[i] = arr[i];
    return arr2;
  }
  function _nonIterableRest() {
    throw new TypeError("Invalid attempt to destructure non-iterable instance.\nIn order to be iterable, non-array objects must have a [Symbol.iterator]() method.");
  }
  function _toPrimitive(input, hint) {
    if (typeof input !== "object" || input === null) return input;
    var prim = input[Symbol.toPrimitive];
    if (prim !== undefined) {
      var res = prim.call(input, hint || "default");
      if (typeof res !== "object") return res;
      throw new TypeError("@@toPrimitive must return a primitive value.");
    }
    return (hint === "string" ? String : Number)(input);
  }
  function _toPropertyKey(arg) {
    var key = _toPrimitive(arg, "string");
    return typeof key === "symbol" ? key : String(key);
  }

  var _excluded = ["text", "voice", "pitch", "rate", "volume", "force", "infiniteResume", "noStop"];
  /**
   * @module EasySpeech
   * @typicalname EasySpeech
   */

  /**
   * Cross browser Speech Synthesis with easy API.
   * This project was created, because it's always a struggle to get the synthesis
   * part of `Web Speech API` running on most major browsers.
   *
   * Setup is very straight forward (see example).
   *
   * @example
   * import EasySpeech from 'easy-speech'
   *
   * const example = async () => {
   *   await EasySpeech.init() // required
   *   await EasySpeech.speak({ 'Hello, world' })
   * }
   *
   * @see https://wicg.github.io/speech-api/#tts-section
   * @see https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis
   * @type {Object}
   */
  var EasySpeech = {};

  /**
   * To support multiple environments (browser, node) we define scope, based
   * on what's available with window as priority, since Browsers are main target.
   * @private
   */
  var scope = typeof globalThis === 'undefined' ? window : globalThis;

  /**
   * @private
   * @type {{
   *  status: String,
      initialized: Boolean,
      speechSynthesis: null|SpeechSynthesis,
      speechSynthesisUtterance: null|SpeechSynthesisUtterance,
      speechSynthesisVoice: null|SpeechSynthesisVoice,
      speechSynthesisEvent: null|SpeechSynthesisEvent,
      speechSynthesisErrorEvent: null|SpeechSynthesisErrorEvent,
      voices: null|Array<SpeechSynthesisVoice>,
      maxLengthExceeded: string,
      defaults: {
        pitch: Number,
        rate: Number,
        volume: Number,
        voice: null|SpeechSynthesisVoice
      },
      handlers: {}
   * }}
   */
  var internal = {
    status: 'created'
  };
  var patches = {};

  /*******************************************************************************
   *
   * AVAILABLE WITHOUT INIT
   *
   ******************************************************************************/

  /**
   * Enable module-internal debugging by passing your own callback function.
   * Debug will automatically pass through all updates to `status`
   *
   * @example
   * import EasySpeech from 'easy-speech'
   * import Log from '/path/to/my/Log'
   *
   * EasySpeech.debug(arg => Log.debug('EasySpeech:', arg))
   *
   * @param {Function} fn A function, which always receives one argument, that
   *  represents a current debug message
   */
  EasySpeech.debug = function (fn) {
    debug = typeof fn === 'function' ? fn : function () {};
  };
  var debug = function debug() {};

  /**
   * Detects all possible occurrences of the main Web Speech API components
   * in the global scope.
   *
   * The returning object will have the following structure (see example).
   *
   * @example
   * EasySpeech.detect()
   *
   * {
   *     speechSynthesis: SpeechSynthesis|undefined,
   *     speechSynthesisUtterance: SpeechSynthesisUtterance|undefined,
   *     speechSynthesisVoice: SpeechSynthesisVoice|undefined,
   *     speechSynthesisEvent: SpeechSynthesisEvent|undefined,
   *     speechSynthesisErrorEvent: SpeechSynthesisErrorEvent|undefined,
   *     onvoiceschanged: Boolean,
   *     onboundary: Boolean,
   *     onend: Boolean,
   *     onerror: Boolean,
   *     onmark: Boolean,
   *     onpause: Boolean,
   *     onresume: Boolean,
   *     onstart: Boolean
   * }
   *
   * @returns {object} An object containing all possible features and their status
   */
  EasySpeech.detect = function () {
    return detectFeatures();
  };

  /** @private **/
  var detectFeatures = function detectFeatures() {
    var features = {};
    ['speechSynthesis', 'speechSynthesisUtterance', 'speechSynthesisVoice', 'speechSynthesisEvent', 'speechSynthesisErrorEvent'].forEach(function (feature) {
      features[feature] = detect(feature);
    });
    features.onvoiceschanged = hasProperty(features.speechSynthesis, 'onvoiceschanged');
    var hasUtterance = hasProperty(features.speechSynthesisUtterance, 'prototype');
    utteranceEvents.forEach(function (event) {
      var name = "on".concat(event);
      features[name] = hasUtterance && hasProperty(features.speechSynthesisUtterance.prototype, name);
    });

    // not published to the outside
    patches.isAndroid = isAndroid();
    patches.isFirefox = isFirefox() || isKaiOS();
    patches.isSafari = isSafari();
    debug("is android: ".concat(!!patches.isAndroid));
    debug("is firefox: ".concat(!!patches.isFirefox));
    debug("is safari: ".concat(!!patches.isSafari));
    return features;
  };

  /** @private **/
  var hasProperty = function hasProperty() {
    var target = arguments.length > 0 && arguments[0] !== undefined ? arguments[0] : {};
    var prop = arguments.length > 1 ? arguments[1] : undefined;
    return Object.hasOwnProperty.call(target, prop) || prop in target || !!target[prop];
  };

  /** @private **/
  var getUA = function getUA() {
    return (scope.navigator || {}).userAgent || '';
  };

  /** @private **/
  var isAndroid = function isAndroid() {
    return /android/i.test(getUA());
  };

  /** @private **/
  var isKaiOS = function isKaiOS() {
    return /kaios/i.test(getUA());
  };

  /** @private **/
  var isFirefox = function isFirefox() {
    // InstallTrigger will soon be deprecated
    if (typeof scope.InstallTrigger !== 'undefined') {
      return true;
    }
    return /firefox/i.test(getUA());
  };

  /** @private **/
  var isSafari = function isSafari() {
    return typeof scope.GestureEvent !== 'undefined';
  };

  /**
   * Common prefixes for browsers that tend to implement their custom names for
   * certain parts of their API.
   * @private
   **/
  var prefixes = ['webKit', 'moz', 'ms', 'o'];

  /**
   * Make the first character of a String uppercase
   * @private
   **/
  var capital = function capital(s) {
    return "".concat(s.charAt(0).toUpperCase()).concat(s.slice(1));
  };

  /**
   * Find a feature in global scope by checking for various combinations and
   * variations of the base-name
   * @param {String} baseName name of the component to look for, must begin with
   *   lowercase char
   * @return {Object|undefined} The component from global scope, if found
   * @private
   **/
  var detect = function detect(baseName) {
    var capitalBaseName = capital(baseName);
    var baseNameWithPrefixes = prefixes.map(function (p) {
      return "".concat(p).concat(capitalBaseName);
    });
    var found = [baseName, capitalBaseName].concat(baseNameWithPrefixes).find(inGlobalScope);
    return scope[found];
  };

  /**
   * Returns, if a given name exists in global scope
   * @private
   * @param name
   * @return {boolean}
   */
  var inGlobalScope = function inGlobalScope(name) {
    return scope[name];
  };

  /**
   * Returns a shallow copy of the current internal status. Depending of the
   * current state this might return an object with only a single field `status`
   * or a complete Object, including detected features, `defaults`, `handlers`
   * and supported `voices`.
   *
   * @example
   * import EasySpeech from 'easy-speech'
   *
   * // uninitialized
   * EasySpeech.status() // { status: 'created' }
   *
   * // after EasySpeech.init
   * EasySpeech.status()
   *
   * {
   *   status: 'init: complete',
   *   initialized: true,
   *   speechSynthesis: speechSynthesis,
   *   speechSynthesisUtterance: SpeechSynthesisUtterance,
   *   speechSynthesisVoice: SpeechSynthesisVoice,
   *   speechSynthesisEvent: SpeechSynthesisEvent,
   *   speechSynthesisErrorEvent: SpeechSynthesisErrorEvent,
   *   voices: [...],
   *   defaults: {
   *     pitch: 1,
   *     rate: 1,
   *     volume: 1,
   *     voice: null
   *   },
   *   handlers: {}
   * }
   *
   * @return {Object} the internal status
   */
  EasySpeech.status = function () {
    return _objectSpread2({}, internal);
  };

  /**
   * Returns a filtered subset of available voices by given
   * parameters. Multiple parameters can be used.
   * @param name {string=} a string that is expected to occur in the voices name; does not need to be the full name
   * @param voiceURI {string=} a string that is expected to occur in the voices voiceURI; does not need to be the full URI
   * @param language {string=} a language code to filter by .lang; short and long-form are accepted
   * @param localService {boolean=} use true/false to include/exclude local/remote voices
   * @return {SpeechSynthesisVoice[]} a list of voices, matching the given rules
   */
  EasySpeech.filterVoices = function (_ref) {
    var name = _ref.name,
      language = _ref.language,
      localService = _ref.localService,
      voiceURI = _ref.voiceURI;
    var voices = internal.voices || [];
    var hasName = typeof name !== 'undefined';
    var hasVoiceURI = typeof voiceURI !== 'undefined';
    var hasLocalService = typeof localService !== 'undefined';
    var hasLang = typeof language !== 'undefined';
    var langCode = hasLang && language.split(/[-_]+/g)[0].toLocaleLowerCase();
    return voices.filter(function (v) {
      if (hasName && v.name.includes(name) || hasVoiceURI && v.voiceURI.includes(voiceURI) || hasLocalService && v.localService === localService) {
        return true;
      }
      if (hasLang) {
        var compareLang = v.lang && v.lang.toLocaleLowerCase();
        return compareLang && (compareLang === langCode || compareLang.indexOf("".concat(langCode, "-")) > -1 || compareLang.indexOf("".concat(langCode, "_")) > -1);
      }
      return false;
    });
  };

  /**
   * Updates the internal status
   * @private
   * @param {String} s the current status to set
   */
  var status = function status(s) {
    debug(s);
    internal.status = s;
  };

  /**
   * This is the function you need to run, before being able to speak.
   * It includes:
   * - feature detection
   * - feature assignment (into internal state)
   * - voices loading
   * - state update
   * - inform caller about success
   *
   * It will load voices by a variety of strategies:
   *
   * - detect and that SpeechSynthesis is basically supported, if not -> fail
   * - load voices directly
   * - if not loaded but `onvoiceschanged` is available: use `onvoiceschanged`
   * - if `onvoiceschanged` is not available: fallback to timeout
   * - if `onvoiceschanged` is fired but no voices available: fallback to timeout
   * - timeout reloads voices in a given `interval` until a `maxTimeout` is reached
   * - if voices are loaded until then -> complete
   * - if no voices found -> fail
   *
   * Note: if once initialized you can't re-init (will skip and resolve to
   * `false`) unless you run `EasySpeech.reset()`.
   *
   * @param maxTimeout {number}[5000] the maximum timeout to wait for voices in ms
   * @param interval {number}[250] the interval in ms to check for voices
   * @param quiet {boolean=} prevent rejection on errors, e.g. if no voices
   * @param maxLengthExceeded {string=} defines what to do, if max text length (4096 bytes) is exceeded:
   * - 'error' - throw an Error
   * - 'none' - do nothing; note that some voices may not speak the text at all without any error or warning
   * - 'warn' - default, raises a warning
   * @return {Promise<Boolean>}
   * @fulfil {Boolean} true, if initialized, false, if skipped (because already
   *   initialized)
   * @reject {Error} - The error `message` property will always begin with
   *   `EasySpeech: ` and contain one of the following:
   *
   *   - `browser misses features` - The browser will not be able to use speech
   *      synthesis at all as it misses crucial features
   *   - `browser has no voices (timeout)` - No voice could be loaded with neither
   *      of the given strategies; chances are high the browser does not have
   *      any voices embedded (example: Chromium on *buntu os')
   */

  EasySpeech.init = function () {
    var _ref2 = arguments.length > 0 && arguments[0] !== undefined ? arguments[0] : {},
      _ref2$maxTimeout = _ref2.maxTimeout,
      maxTimeout = _ref2$maxTimeout === void 0 ? 5000 : _ref2$maxTimeout,
      _ref2$interval = _ref2.interval,
      interval = _ref2$interval === void 0 ? 250 : _ref2$interval,
      quiet = _ref2.quiet,
      maxLengthExceeded = _ref2.maxLengthExceeded;
    return new Promise(function (resolve, reject) {
      if (internal.initialized) {
        return resolve(false);
      }
      EasySpeech.reset();
      status('init: start');

      // there may be the case, that the browser needs to load using a timer
      // so we declare it at the top to make sure the interval is always cleared
      // when we exit the Promise via fail / complete
      var timer;
      var voicesChangedListener;
      var completeCalled = false;
      internal.maxLengthExceeded = maxLengthExceeded || 'warn';
      var fail = function fail(errorMessage) {
        status("init: failed (".concat(errorMessage, ")"));
        clearInterval(timer);
        internal.initialized = false;

        // we have the option to fail quiet here
        return quiet ? resolve(false) : reject(new Error("EasySpeech: ".concat(errorMessage)));
      };
      var complete = function complete() {
        // avoid race-conditions between listeners and timeout
        if (completeCalled) {
          return;
        }
        status('init: complete');

        // set flags immediately
        completeCalled = true;
        internal.initialized = true;

        // cleanup events and timer
        clearInterval(timer);
        speechSynthesis.onvoiceschanged = null;
        if (voicesChangedListener) {
          speechSynthesis.removeEventListener('voiceschanged', voicesChangedListener);
        }

        // all done
        return resolve(true);
      };

      // before initializing we force-detect all required browser features
      var features = detectFeatures();
      var hasAllFeatures = !!features.speechSynthesis && !!features.speechSynthesisUtterance;
      if (!hasAllFeatures) {
        return fail('browser misses features');
      }

      // assign all detected features to our internal definitions
      Object.keys(features).forEach(function (feature) {
        internal[feature] = features[feature];
      });

      // start initializing
      var speechSynthesis = internal.speechSynthesis;
      var voicesLoaded = function voicesLoaded() {
        var voices = speechSynthesis.getVoices() || [];
        if (voices.length > 0) {
          internal.voices = voices;
          status("voices loaded: ".concat(voices.length));

          // if we find a default voice, set it as default
          internal.defaultVoice = voices.find(function (v) {
            return v["default"];
          });

          // otherwise let's stick to the first one we can find by locale
          if (!internal.defaultVoice) {
            var language = (scope.navigator || {}).language || '';
            var filtered = EasySpeech.filterVoices({
              language: language
            });
            if (filtered.length > 0) {
              internal.defaultVoice = filtered[0];
            }
          }

          // otherwise let's use the first element in the array
          if (!internal.defaultVoice) {
            internal.defaultVoice = voices[0];
          }
          return true;
        }
        return false;
      };
      status('init: voices');

      // best case: detect if voices can be loaded directly
      if (voicesLoaded()) {
        return complete();
      }

      // last possible fallback method: run a timer until max. timeout and reload
      var loadViaTimeout = function loadViaTimeout() {
        status('init: voices (timer)');
        var timeout = 0;
        timer = setInterval(function () {
          if (voicesLoaded()) {
            return complete();
          }
          if (timeout > maxTimeout) {
            return fail('browser has no voices (timeout)');
          }
          timeout += interval;
        }, interval);
      };

      // detect if voices can be loaded after onveoiceschanged,
      // but only if the browser supports this event
      if (features.onvoiceschanged) {
        status('init: voices (onvoiceschanged)');
        speechSynthesis.onvoiceschanged = function () {
          if (voicesLoaded()) {
            return complete();
          }

          // xxx: some browsers (like chrome on android still have not all
          // voices loaded at this point, whichs is why we need to enter
          // the timeout-based method here.
          return loadViaTimeout();
        };

        // xxx: there is an edge-case where browser provide onvoiceschanged,
        // but they never load the voices, so init would never complete
        // in such case we need to fail after maxTimeout
        setTimeout(function () {
          if (voicesLoaded()) {
            return complete();
          }
          return fail('browser has no voices (timeout)');
        }, maxTimeout);
      } else {
        // this is a very problematic case, since we don't really know, whether
        // this event will fire at all, so we need to setup both a listener AND
        // run the timeout and make sure on of them "wins"
        // affected browsers may be: MacOS Safari
        if (hasProperty(speechSynthesis, 'addEventListener')) {
          status('init: voices (addEventListener)');
          voicesChangedListener = function voicesChangedListener() {
            if (voicesLoaded()) {
              return complete();
            }
          };
          speechSynthesis.addEventListener('voiceschanged', voicesChangedListener);
        }

        // for all browser not supporting onveoiceschanged we start a timer
        // until we reach a certain timeout and try to get the voices
        loadViaTimeout();
      }
    });
  };

  /**
   * Placed as first line in functions that require `EasySpeech.init` before they
   * can run.
   * @param {boolean=} force set to true to force-skip check
   * @private
   */
  var ensureInit = function ensureInit() {
    var _ref3 = arguments.length > 0 && arguments[0] !== undefined ? arguments[0] : {},
      force = _ref3.force;
    if (!force && !internal.initialized) {
      throw new Error('EasySpeech: not initialized. Run EasySpeech.init() first');
    }
  };

  /*******************************************************************************
   *
   * AVAILABLE ONLY AFTER INIT
   *
   ******************************************************************************/

  /**
   * Returns all available voices.
   *
   * @condition `EasySpeech.init` must have been called and resolved to `true`
   * @return {Array<SpeechSynthesisVoice>}
   */
  EasySpeech.voices = function () {
    ensureInit();
    return internal.voices;
  };

  /**
   * Attaches global/default handlers to every utterance instance. The handlers
   * will run in parallel to any additional handlers, attached when calling
   * `EasySpeech.speak`
   *
   * @condition `EasySpeech.init` must have been called and resolved to `true`
   *
   * @param {Object} handlers
   * @param {function=} handlers.boundary - optional, event handler
   * @param {function=} handlers.end - optional, event handler
   * @param {function=} handlers.error - optional, event handler
   * @param {function=} handlers.mark - optional, event handler
   * @param {function=} handlers.pause - optional, event handler
   * @param {function=} handlers.resume - optional, event handler
   * @param {function=} handlers.start - optional, event handler
   *
   * @return {Object} a shallow copy of the Object, containing all global handlers
   */
  EasySpeech.on = function (handlers) {
    ensureInit();
    utteranceEvents.forEach(function (name) {
      var handler = handlers[name];
      if (validate.handler(handler)) {
        internal.handlers[name] = handler;
      }
    });
    return _objectSpread2({}, internal.handlers);
  };

  /**
   * We use these keys to search for these events in handler objects and defaults
   * @private
   */
  var utteranceEvents = ['boundary', 'end', 'error', 'mark', 'pause', 'resume', 'start'];

  /**
   * Internal validation of passed parameters
   * @private
   */
  var validate = {
    isNumber: function isNumber(n) {
      return typeof n === 'number' && !Number.isNaN(n);
    },
    pitch: function pitch(p) {
      return validate.isNumber(p) && p >= 0 && p <= 2;
    },
    volume: function volume(v) {
      return validate.isNumber(v) && v >= 0 && v <= 1;
    },
    rate: function rate(r) {
      return validate.isNumber(r) && r >= 0.1 && r <= 10;
    },
    text: function text(t) {
      return typeof t === 'string';
    },
    handler: function handler(h) {
      return typeof h === 'function';
    },
    // we prefer duck typing here, mostly because there are cases where
    // SpeechSynthesisVoice is not defined on global scope but is supported
    // when using getVoices().
    voice: function voice(v) {
      return v && v.lang && v.name && v.voiceURI;
    }
  };

  /**
   * Sets defaults for utterances. Invalid values will be ignored without error
   * or warning.
   *
   * @see https://wicg.github.io/speech-api/#utterance-attributes
   * @param {object=} options - Optional object containing values to set values
   * @param {object=} options.voice - Optional `SpeechSynthesisVoice` instance or
   *  `SpeechSynthesisVoice`-like Object
   * @param {number=} options.pitch - Optional pitch value >= 0 and <= 2
   * @param {number=} options.rate - Optional rate value >= 0.1 and <= 10
   * @param {number=} options.volume - Optional volume value >= 0 and <= 1
   *
   * @return {object} a shallow copy of the current defaults
   */
  EasySpeech.defaults = function (options) {
    ensureInit();
    if (options) {
      internal.defaults = internal.defaults || {};
      ['voice', 'pitch', 'rate', 'volume'].forEach(function (name) {
        var value = options[name];
        var isValid = validate[name];
        if (isValid(value)) {
          internal.defaults[name] = value;
        }
      });
    }
    return _objectSpread2({}, internal.defaults);
  };

  /**
   * Determines the current voice and makes sure, there is always a voice returned
   * @private
   * @param voice
   * @return {*|SpeechSynthesisVoice|{}}
   */
  var getCurrentVoice = function getCurrentVoice(voice) {
    var _internal$defaults, _internal$voices;
    return voice || ((_internal$defaults = internal.defaults) === null || _internal$defaults === void 0 ? void 0 : _internal$defaults.voice) || internal.defaultVoice || ((_internal$voices = internal.voices) === null || _internal$voices === void 0 ? void 0 : _internal$voices[0]);
  };

  /**
   * Creates a new `SpeechSynthesisUtterance` instance
   * @private
   * @param text
   */
  var createUtterance = function createUtterance(text) {
    var UtteranceClass = internal.speechSynthesisUtterance;
    return new UtteranceClass(text);
  };

  /**
   * Speaks a voice by given parameters, constructs utterance by best possible
   * combinations of parameters and defaults.
   *
   * If the given utterance parameters are missing or invalid, defaults will be
   * used as fallback.
   *
   * @example
   * const voice = EasySpeech.voices()[10] // get a voice you like
   *
   * EasySpeech.speak({
   *   text: 'Hello, world',
   *   voice: voice,
   *   pitch: 1.2,  // a little bit higher
   *   rate: 1.7, // a little bit faster
   *   boundary: event => console.debug('word boundary reached', event.charIndex),
   *   error: e => notify(e)
   * })
   *
   * @param {object} options - required options
   * @param {string} text - required text to speak
   * @param {object=} voice - optional `SpeechSynthesisVoice` instance or
   *   structural similar object (if `SpeechSynthesisUtterance` is not supported)
   * @param {number=} options.pitch - Optional pitch value >= 0 and <= 2
   * @param {number=} options.rate - Optional rate value >= 0.1 and <= 10
   * @param {number=} options.volume - Optional volume value >= 0 and <= 1
   * @param {boolean=} options.force - Optional set to true to force speaking, no matter the internal state
   * @param {boolean=} options.infiniteResume - Optional, force or prevent internal resumeInfinity pattern
   * @param {boolean=} options.noStop - Optional, if true will not stop current voices
   * @param {object=} handlers - optional additional local handlers, can be
   *   directly added as top-level properties of the options
   * @param {function=} handlers.boundary - optional, event handler
   * @param {function=} handlers.end - optional, event handler
   * @param {function=} handlers.error - optional, event handler
   * @param {function=} handlers.mark - optional, event handler
   * @param {function=} handlers.pause - optional, event handler
   * @param {function=} handlers.resume - optional, event handler
   * @param {function=} handlers.start - optional, event handler
   *
   * @return {Promise<SpeechSynthesisEvent|SpeechSynthesisErrorEvent>}
   * @fulfill {SpeechSynthesisEvent} Resolves to the `end` event
   * @reject {SpeechSynthesisEvent} rejects using the `error` event
   */
  EasySpeech.speak = function (_ref4) {
    var text = _ref4.text,
      voice = _ref4.voice,
      pitch = _ref4.pitch,
      rate = _ref4.rate,
      volume = _ref4.volume,
      force = _ref4.force,
      infiniteResume = _ref4.infiniteResume,
      noStop = _ref4.noStop,
      handlers = _objectWithoutProperties(_ref4, _excluded);
    ensureInit({
      force: force
    });
    if (!validate.text(text)) {
      throw new Error('EasySpeech: at least some valid text is required to speak');
    }
    if (new TextEncoder().encode(text).length > 4096) {
      var message = 'EasySpeech: text exceeds max length of 4096 bytes, which will not work with some voices.';
      switch (internal.maxLengthExceeded) {
        case 'none':
          break;
        case 'error':
          throw new Error(message);
        case 'warn':
        default:
          console.warn(message);
      }
    }
    var getValue = function getValue(options) {
      var _internal$defaults2;
      var _Object$entries$ = _slicedToArray(Object.entries(options)[0], 2),
        name = _Object$entries$[0],
        value = _Object$entries$[1];
      if (validate[name](value)) {
        return value;
      }
      return (_internal$defaults2 = internal.defaults) === null || _internal$defaults2 === void 0 ? void 0 : _internal$defaults2[name];
    };
    return new Promise(function (resolve, reject) {
      status('init speak');
      var utterance = createUtterance(text);
      var currentVoice = getCurrentVoice(voice);

      // XXX: if we force-speak, we may not get a current voice!
      // This may occur when the browser won't load voices but
      // provides SpeechSynth and SpeechSynthUtterance.
      // We then might at least try to speak something with defaults
      if (currentVoice) {
        utterance.voice = currentVoice;
        utterance.lang = currentVoice.lang;
        utterance.voiceURI = currentVoice.voiceURI;
      }
      utterance.text = text;
      utterance.pitch = getValue({
        pitch: pitch
      });
      utterance.rate = getValue({
        rate: rate
      });
      utterance.volume = getValue({
        volume: volume
      });
      var isMsNatural = utterance.voice && utterance.voice.name && utterance.voice.name.toLocaleLowerCase().includes('(natural)');
      debugUtterance(utterance, {
        isMsNatural: isMsNatural
      });
      utteranceEvents.forEach(function (name) {
        var _internal$handlers;
        var fn = handlers[name];
        if (validate.handler(fn)) {
          utterance.addEventListener(name, fn);
        }
        if ((_internal$handlers = internal.handlers) !== null && _internal$handlers !== void 0 && _internal$handlers[name]) {
          utterance.addEventListener(name, internal.handlers[name]);
        }
      });

      // always attached are start, end and error listeners

      // XXX: chrome won't play longer tts texts in one piece and stops after a few
      // words. We need to add an intervall here in order prevent this. See:
      // https://stackoverflow.com/questions/21947730/chrome-speech-synthesis-with-longer-texts
      //
      // XXX: this apparently works only on chrome desktop, while it breaks chrome
      // mobile (android), so we need to detect chrome desktop
      //
      // XXX: resumeInfinity breaks on firefox macOs so we need to avoid it there
      // as well. Since we don't need it in FF anyway, we can safely skip there
      //
      // XXX: resumeInfinity is also incompatible with older safari ios versions
      // so we skip it on safari, too.
      //
      // XXX: we can force-enable or force-disable infiniteResume via flag now and
      // use the deterministic approach if it's not a boolean value
      utterance.addEventListener('start', function () {
        patches.paused = false;
        patches.speaking = true;
        var defaultResumeInfinity = !isMsNatural && !patches.isFirefox && !patches.isSafari && patches.isAndroid !== true;
        var useResumeInfinity = typeof infiniteResume === 'boolean' ? infiniteResume : defaultResumeInfinity;
        if (useResumeInfinity) {
          resumeInfinity(utterance);
        }
      });
      utterance.addEventListener('end', function (endEvent) {
        status('speak complete');
        patches.paused = false;
        patches.speaking = false;
        clearTimeout(timeoutResumeInfinity);
        resolve(endEvent);
      });
      utterance.addEventListener('error', function () {
        var errorEvent = arguments.length > 0 && arguments[0] !== undefined ? arguments[0] : {};
        status("speak failed: ".concat(errorEvent.message));
        patches.paused = false;
        patches.speaking = false;
        clearTimeout(timeoutResumeInfinity);
        reject(errorEvent);
      });

      // make sure we have no mem-leak
      clearTimeout(timeoutResumeInfinity);

      // do not cancel currently playing voice, if noStop option is true explicitly.
      if (!(noStop === true)) {
        internal.speechSynthesis.cancel();
      }
      setTimeout(function () {
        return internal.speechSynthesis.speak(utterance);
      }, 10);
    });
  };

  /** @private **/
  var debugUtterance = function debugUtterance(_ref5) {
    var voice = _ref5.voice,
      pitch = _ref5.pitch,
      rate = _ref5.rate,
      volume = _ref5.volume;
    var _ref6 = arguments.length > 1 && arguments[1] !== undefined ? arguments[1] : {},
      _ref6$isMsNatural = _ref6.isMsNatural,
      isMsNatural = _ref6$isMsNatural === void 0 ? false : _ref6$isMsNatural;
    debug("utterance: voice=".concat(voice === null || voice === void 0 ? void 0 : voice.name, " volume=").concat(volume, " rate=").concat(rate, " pitch=").concat(pitch, " isMsNatural=").concat(isMsNatural));
  };

  /**
   * Timer variable to clear interval
   * @private
   */
  var timeoutResumeInfinity;

  /**
   * Fixes long texts in some browsers
   * @private
   * @param target
   */
  function resumeInfinity(target) {
    // prevent memory-leak in case utterance is deleted, while this is ongoing
    if (!target && timeoutResumeInfinity) {
      debug('force-clear timeout');
      return scope.clearTimeout(timeoutResumeInfinity);
    }

    // only execute on speaking utterances, otherwise paused
    // utterances will get resumed, thus breaking user experience
    // include internal patching, since some systems have problems with
    // pause/resume and updateing the internal state on speechSynthesis
    var _internal$speechSynth = internal.speechSynthesis,
      paused = _internal$speechSynth.paused,
      speaking = _internal$speechSynth.speaking;
    var isSpeaking = speaking || patches.speaking;
    var isPaused = paused || patches.paused;
    debug("resumeInfinity isSpeaking=".concat(isSpeaking, " isPaused=").concat(isPaused));
    if (isSpeaking && !isPaused) {
      internal.speechSynthesis.pause();
      internal.speechSynthesis.resume();
    }
    timeoutResumeInfinity = scope.setTimeout(function () {
      resumeInfinity(target);
    }, 5000);
  }

  /**
   * Cancels the current speaking, if any running
   */
  EasySpeech.cancel = function () {
    ensureInit();
    status('cancelling');
    internal.speechSynthesis.cancel();
    patches.paused = false;
    patches.speaking = false;
  };

  /**
   * Resumes to speak, if any paused
   */
  EasySpeech.resume = function () {
    ensureInit();
    status('resuming');
    patches.paused = false;
    patches.speaking = true;
    internal.speechSynthesis.resume();
  };

  /**
   * Pauses the current speaking, if any running
   */
  EasySpeech.pause = function () {
    ensureInit();
    status('pausing');

    // exec pause on Android causes speech to end but not to fire end-event
    // se we simply do it manually instead of pausing
    if (patches.isAndroid) {
      debug('patch pause on Android with cancel');
      return internal.speechSynthesis.cancel();
    }
    internal.speechSynthesis.pause();
    // in some cases, pause does not update the internal state,
    // so we need to update it manually using an own state
    patches.paused = true;
    patches.speaking = false;
  };

  /**
   * Resets the internal state to a default-uninitialized state
   */
  EasySpeech.reset = function () {
    Object.assign(internal, {
      status: 'reset',
      initialized: false,
      speechSynthesis: null,
      speechSynthesisUtterance: null,
      speechSynthesisVoice: null,
      speechSynthesisEvent: null,
      speechSynthesisErrorEvent: null,
      voices: null,
      defaultVoice: null,
      defaults: {
        pitch: 1,
        rate: 1,
        volume: 1,
        voice: null
      },
      handlers: {}
    });
  };

  return EasySpeech;

})();

;
/* tts-lexicon.js: medical pronunciation dictionary for the Listen player (Dec 4 2026, Dr. Rivero: the reader said
 * "syncope" wrong; he asked for a medical pronunciation dictionary so the voices say medical words correctly).
 *
 * The data is data/pronunciation-lexicon.json (built by tools/tts/build_lexicon.py from data/pronunciation-house.json
 * and the Telnyx open medical pronunciation dictionary, CC BY 4.0). The Listen builds (tools/academy/apply_listen.py,
 * tools/journal_club/apply_study_tools.py) bundle this file and write the compact data into the placeholder below, so
 * the dictionary travels inside the fingerprinted player script and works offline wherever the player does.
 *
 * Only the SPOKEN text is changed, at the moment a sentence is spoken: the page text, the sentence map and the
 * highlights are never touched.
 *   RCMLex.device(text)  -> text for the device voices (Web Speech): words replaced by a respelling ("sing-kuh-pee")
 *   RCMLex.piper(text)   -> {text, segs} for the natural (Piper) voices: segs is [{t:"plain text"} | {p:"IPA", t:"fallback"}];
 *                           the Piper worker turns {p} into phonemes directly (espeak-ng IPA), so the model hears the
 *                           exact pronunciation; {t} goes through the normal espeak phonemizer
 * Matching: whole words only (never inside another word), case-insensitive unless the entry is case-sensitive
 * (acronyms), plus a plain plural or possessive ("-s", "'s") unless the entry says not to.
 * Source file: edit this, then run tools/academy/apply_listen.py and tools/journal_club/apply_study_tools.py.
 *
 * Data credit: includes data from the Telnyx Medical Pronunciation Dictionary
 * (https://github.com/team-telnyx/medical-pronunciation-dictionary), (c) 2026 Telnyx, Inc., licensed CC BY 4.0
 * (https://creativecommons.org/licenses/by/4.0/); filtered and converted for this site (see data/pronunciation/NOTICE.md).
 */
(function (root) {
  "use strict";
  var DATA = {"v":1,"langs":{"en":[["abiraterone",0,0,"əbˈɪɹətɚɹoʊn"],["acarbose",0,0,"ˈækɑːɹboʊs"],["acetaminophen",0,0,"əsˌiːtəmˈɪnəfən"],["acetazolamide",0,0,"əsˌiːtəzˈoʊləmˌaɪd"],["acidosis",0,0,"ˌæsɪdˈoʊsɪs"],["acyclovir",0,0,"eɪsˈaɪkləvɪɹ"],["adventitia",0,0,"ˌædvɛntˈɪʃə"],["adynamic",0,0,"ˌeɪdaɪnˈæmɪk"],["AKI",1,"A.K.I","ˌeɪkˌeɪˈaɪ"],["albumin",0,0,"ælbjˈuːmɪn"],["albuminuria",0,0,"ælbjˌuːmɪnˈʊɹiə"],["albuterol",0,0,"ælbjˈuːtɚɹɑːl"],["aldosterone",0,0,"ældˈɑːstəɹˌoʊn"],["alfuzosin",0,0,"ælfjˈuːzoʊsɪn"],["alirocumab",0,0,"ælɪɹˈɑːkuːmæb"],["allopurinol",0,0,"ˌæloʊpjˈʊɹɪnˌɔːl"],["alogliptin",0,0,"ˌæloʊɡlˈɪptɪn"],["amikacin",0,0,"ˌæmɪkˈeɪsɪn"],["aminoglycoside",0,0,"əmˌiːnoʊɡlˈaɪkəsˌaɪd"],["amiodarone",0,0,"ˌæmiˈoʊdəɹˌoʊn"],["amitriptyline",0,0,"ˌæmɪtɹˈɪptəliːn"],["amlodipine",0,0,"æmlˈoʊdɪpˌiːn"],["amphotericin",0,0,"ˌæmfoʊtˈɛɹɪsɪn"],["anasarca",0,0,"ˌænəsˈɑːɹkə"],["anastomosis",0,0,"ənˌæstəmˈoʊsɪs"],["ANCA",3,"ann-kuh"],["aneurysm",0,0,"ˈænjɚɹɪzəm"],["angiotensin",0,0,"ˌændʒioʊtˈɛnsɪn"],["anus",0,0,"ˈeɪnəs"],["APD",1,"A.P.D","ˌeɪpˌiːdˈiː"],["apixaban",0,"a-pix-a-ban","əpˈɪksəbæn"],["apnea",0,0,"æpnˈiːə"],["appendectomy",0,0,"ˌæpəndˈɛktəmi"],["arrhythmia",0,0,"əɹˈɪðmiə"],["arteriovenous",0,0,"ɑːɹtˌɪɹioʊvˈiːnəs"],["arthroplasty",0,0,"ˈɑːɹθɹoʊplˌæsti"],["ascites",2,0,"əsˈaɪtiːz"],["ataxia",0,0,"ətˈæksiə"],["atezolizumab",0,"a-tez-oh-liz-oo-mab","ətˌɛzoʊlˈɪzjuːmæb"],["atherosclerosis",0,0,"ˌæθɚɹoʊskləɹˈoʊsɪs"],["atorvastatin",0,"a-tor-va-stat-in","ətˌɔːɹvəstˈætɪn"],["atrasentan",0,0,"ˌætɹəsˈɛntæn"],["atrioventricular",0,0,"ˌeɪtɹioʊvɛntɹˈɪkjəlɚ"],["AVF",1,"A.V.F","ˌeɪvˌiːˈɛf"],["AVG",1,"A.V.G"],["azathioprine",0,0,"ˌæzəθˈaɪəpɹˌiːn"],["azotemia",0,0,"ˌæzətˈiːmiə"],["benralizumab",0,0,"bˌɛnɹəlˈɪzjʊmˌæb"],["bevacizumab",0,0,"bɛvəsˈɪzjuːmæb"],["bradycardia",0,0,"bɹˌædikˈɑːɹdiə"],["bronchiectasis",0,0,"bɹˌɑːŋkiˈɛktəsɪs"],["bronchitis",0,0,"bɹɑːŋkˈaɪtɪs"],["bronchoscopy",0,0,"bɹɑːŋkˈɑːskəpi"],["budesonide",0,"byoo-deh-soh-nide","bjuːdˈɛsənaɪd"],["bumetanide",0,0,"bjumˈɛtənˌaɪd"],["bupropion",0,0,"bjupɹˈoʊpiɑːn"],["calcineurin",0,0,"kˌælsɪnjˈʊɹɪn"],["calcitonin",0,0,"kˌælsɪtˈoʊnɪn"],["calcitriol",0,0,"kˌælsɪtɹˈaɪɔːl"],["canagliflozin",0,"kan-ah-gli-floh-zin","kˌænəɡlɪflˈoʊzɪn"],["cannulation",0,0,"kˌænjʊlˈeɪʃən"],["CAPD",1,"C.A.P.D","sˌiːˌeɪpˌiːdˈiː"],["capsule",0,0,"kˈæpsəl"],["carbamazepine",0,0,"kˌɑːɹbəmˈæzəpiːn"],["carboplatin",0,0,"kɑːɹbˈoʊplætɪn"],["cardiomyopathy",0,0,"kˌɑːɹdioʊmaɪˈɑːpəθi"],["carvedilol",0,0,"kˈɑːɹvɛdɪlɔːl"],["cefaclor",0,0,"sˈɛfəklɔːɹ"],["cefepime",0,"sef-e-peem","sˈɛfəpiːm"],["ceftriaxone",0,0,"sˌɛftɹaɪˈæksoʊn"],["cefuroxime",0,"se-fyoor-ox-eem","sˌɛfjʊɹˈɑːksiːm"],["celecoxib",0,0,"sˌɛləkˈɑːksɪb"],["cephalexin",0,0,"sˌɛfəlˈɛksɪn"],["cetirizine",0,0,"sətˈɪɹɪzˌiːn"],["chlorthalidone",0,0,"klɔːɹθˈælɪdˌoʊn"],["cholecalciferol",0,0,"kˌoʊləkælsˈɪfɚɹˌɔːl"],["cholecystectomy",0,0,"kˌoʊləsɪstˈɛktəmi"],["cholelithiasis",0,0,"kˌoʊləlɪθˈaɪəsɪs"],["cholestasis",0,0,"kˌoʊləstˈeɪsɪs"],["cimetidine",0,"sy-met-ih-deen","saɪmˈɛtɪdiːn"],["cinacalcet",0,0,"sˌɪnəkˈælsɛt"],["ciprofloxacin",0,0,"sˌaɪpɹoʊflˈɑːksəsɪn"],["cirrhosis",0,0,"sɪɹˈoʊsɪs"],["cisplatin",0,0,"sˈɪsplætɪn"],["citalopram",0,0,"sɪtˈæləpɹæm"],["CKD",1,"C.K.D"],["clindamycin",0,"klin-dah-my-sin"],["clopidogrel",0,"kloh-pid-oh-grel","kloʊpˈɪdəɡɹɛl"],["coryza",0,"koh-ry-zah","kəɹˈaɪzə"],["creatine",0,0,"kɹˈiːətˌiːn"],["creatinine",0,0,"kɹiːˈætɪnˌiːn"],["cricothyroidotomy",0,0,"kɹˌaɪkoʊθˌaɪɹɔɪdˈɑːtəmi"],["CRRT",1,"C.R.R.T"],["cyclophosphamide",0,0,"sˌaɪkloʊfˈɑːsfəmˌaɪd"],["cyclosporine",0,0,"sˌaɪkloʊspˈɔːɹiːn"],["dabigatran",0,0,"dəbɪɡˈætɹæn"],["dapagliflozin",0,0,"dˌæpəɡlɪflˈoʊzɪn"],["daprodustat",0,0,"dˌæpɹoʊdˈʌstæt"],["daptomycin",0,0,"dˌæptoʊmˈaɪsɪn"],["darbepoetin",0,0,"dˌɑːɹbəpˈoʊətɪn"],["denosumab",0,0,"dɛnˈoʊsuːmˌæb"],["dermis",0,0,"dˈɜːmɪs"],["desmopressin",0,0,"dˌɛzmoʊpɹˈɛsɪn"],["dexamethasone",0,0,"dˌɛksəmˈɛθəsoʊn"],["dialysate",0,0,"daɪˈæləsˌeɪt"],["diaphysis",0,0,"daɪˈæfəsɪs"],["diclofenac",0,0,"daɪklˈoʊfənæk"],["diltiazem",0,0,"dɪltˈaɪəzəm"],["diphenhydramine",0,0,"dˌaɪfɛnhˈaɪdɹəmˌiːn"],["diuresis",0,0,"dˌaɪjʊɹˈiːsɪs"],["diuretic",0,0,"dˌaɪjʊɹˈɛɾɪk"],["diverticulitis",0,0,"dˌaɪvɚtˌɪkjəlˈaɪtɪs"],["docetaxel",0,0,"dˌoʊsɪtˈæksɛl"],["doxorubicin",0,0,"dˌɑːksəɹˈuːbɪsɪn"],["doxycycline",0,0,"dˌɑːksisˈaɪkliːn"],["dulaglutide",0,0,"dˌuːləɡlˈuːtaɪd"],["duloxetine",0,0,"dulˈɑːksətiːn"],["duodenum",0,0,"dˌuːədˈiːnəm"],["durvalumab",0,0,"dɜːvˈæljʊmæb"],["dutasteride",0,0,"dutˈæstəɹˌaɪd"],["dysarthria",0,0,"dɪsˈɑːɹθɹiə"],["dyspnea",0,0,"dɪspnˈiːə"],["dysuria",0,0,"dɪsjˈʊɹiə"],["eculizumab",0,0,"ˌɛkjʊlˈɪzjʊmˌæb"],["edema",0,0,"ɪdˈiːmə"],["edematous",0,0,"ɪdˈɛmətəs"],["eGFR",1,"E G F R"],["eKt/V",3,"equilibrated K T over V",0,"equilibrated K T over V"],["embolism",0,0,"ˈɛmbəlɪzəm"],["empagliflozin",0,0,"ˌɛmpəɡlɪflˈoʊzɪn"],["enalapril",0,0,"ɪnˈæləpɹɪl"],["endoscopy",0,"en-dos-koh-pee","ɛndˈɑːskəpi"],["endotoxemia",0,0,"ˌɛndoʊtɑːksˈiːmiə"],["enzalutamide",0,0,"ɛnzəlˈuːtəmaɪd"],["epidural",0,0,"ˌɛpɪdˈʊɹəl"],["epinephrine",0,0,"ˌɛpɪnˈɛfɹɪn"],["epiphysis",0,0,"ɪpˈɪfəsɪs"],["eplerenone",0,"e-pler-e-none","ɪplˈɛɹɪnˌoʊn"],["epoetin",0,0,"ɛpˈoʊətɪn"],["ergocalciferol",0,0,"ˌɜːɡoʊkælsˈɪfɚɹˌɔːl"],["ertapenem",0,0,"ˌɜːtəpˈɛnəm"],["erysipelas",0,0,"ˌɛɹɪsˈɪpələs"],["erythema",0,0,"ˌɛɹɪθˈiːmə"],["erythropoiesis",0,0,"ɪɹˌɪθɹoʊpɔɪˈiːsɪs"],["erythropoietin",0,0,"ɪɹˌɪθɹoʊpˈɔɪətɪn"],["ESA",1,"E.S.A","ˌiːˌɛsˈeɪ"],["escitalopram",0,0,"ˌɛsɪtˈæləpɹæm"],["ESKD",1,"E.S.K.D","ˌiːˌɛskˌeɪdˈiː"],["esomeprazole",0,0,"ˌɛsoʊmˈɛpɹəzˌoʊl"],["esophagitis",0,0,"ɪsˌɑːfədʒˈaɪtɪs"],["ESRD",1,"E.S.R.D","ˌiːˌɛsˌɑːɹdˈiː"],["etelcalcetide",0,0,"ɛtˌɛlkˈælsətˌaɪd"],["ethambutol",0,"e-tham-byoo-tol","ɛθˈæmbjətɔːl"],["euvolemic",0,0,"jˌuːvoʊlˈiːmɪk"],["everolimus",0,0,"ˌɛvɚɹˈoʊlɪməs"],["ezetimibe",0,0,"ɪzˈɛtəmaɪb"],["Fabry",3,0,"fˈɑːbɹi"],["facial",0,"fay-shal"],["fascia",0,0,"fˈæʃiə"],["febuxostat",0,0,"fɛbˈʌksoʊstˌæt"],["felodipine",0,0,"fɪlˈoʊdɪpˌiːn"],["fenofibrate",0,"fen-oh-fye-brate","fˌɛnoʊfˈaɪbɹeɪt"],["finasteride",0,0,"fɪnˈæstəɹˌaɪd"],["finerenone",0,0,"fɪnˈɛɹənˌoʊn"],["flecainide",0,0,"flˈɛkənaɪd"],["fluconazole",0,0,"flukˈɑːnəzoʊl"],["fludrocortisone",0,"floo-dro-kor-tih-zone","flˌuːdɹoʊkˈɔːɹtɪsoʊn"],["fluvastatin",0,0,"fluːvˈæstətɪn"],["fumarate",0,0,"fjˈuːmɚɹeɪt"],["furosemide",0,0,"fjʊɹˈoʊsəmˌaɪd"],["gastrectomy",0,"gas-trek-toh-mee"],["gemcitabine",0,0,"dʒɛmsˈɪtəbiːn"],["gemfibrozil",0,0,"dʒɛmfˈaɪbɹoʊzɪl"],["gentamicin",0,"jen-ta-my-sin","dʒˌɛntəmˈaɪsɪn"],["glibenclamide",0,0,"ɡlaɪbˈɛŋkləmˌaɪd"],["glomerular",0,0,"ɡloʊmˈɛɹjʊlɚ"],["glomeruli",2,0,"ɡloʊmˈɛɹjʊlaɪ"],["glomerulonephritis",0,0,"ɡloʊmˌɛɹjʊloʊnɪfɹˈaɪɾɪs"],["glomerulopathy",0,0,"ɡloʊmˌɛɹjʊlˈɑːpəθi"],["glomerulosclerosis",0,0,"ɡloʊmˌɛɹjʊloʊskləɹˈoʊsɪs"],["glomerulus",0,0,"ɡloʊmˈɛɹjʊləs"],["glyburide",0,0,"ɡlˈaɪbjʊɹˌaɪd"],["haloperidol",0,0,"hˌæloʊpˈɛɹɪdɔːl"],["HD",1,"H.D"],["hematemesis",0,"hee-ma-tem-eh-sis","hˌɛmətˈɛməsɪs"],["hematuria",0,0,"hˌiːmətˈʊɹiə"],["hemodiafiltration",0,0,"hˌiːmoʊdˌaɪəfɪltɹˈeɪʃən"],["hemodialysis",0,0,"hˌiːmoʊdaɪˈæləsɪs"],["hemolysis",0,0,"hɪmˈɑːlɪsɪs"],["hemoptysis",0,0,"hɪmˈɑːptəsɪs"],["hemothorax",0,0,"hˌiːmoʊθˈɔːɹæks"],["hilum",0,0,"hˈaɪləm"],["hydralazine",0,"hy-dral-a-zeen","haɪdɹˈæləzˌiːn"],["hydrochlorothiazide",0,0,"hˌaɪdɹoʊklˌɔːɹoʊθˈaɪəzˌaɪd"],["hydrocortisone",0,0,"hˌaɪdɹoʊkˈɔːɹtɪsoʊn"],["hydronephrosis",0,0,"hˌaɪdɹoʊnɪfɹˈoʊsɪs"],["hydroxychloroquine",0,0,"haɪdɹˌɑːksiklˈɔːɹəkwˌɪn"],["hyperchloremic",0,0,"hˌaɪpɚklɔːɹˈiːmɪk"],["hypercholesterolemia",0,0,"hˌaɪpɚkəlˌɛstɚɹəlˈiːmiə"],["hyperkalemia",0,0,"hˌaɪpɚkəlˈiːmiə"],["hyperkalemic",0,0,"hˌaɪpɚkəlˈiːmɪk"],["hyperlipidemia",0,0,"hˌaɪpɚlˌɪpɪdˈiːmiə"],["hypernatremia",0,0,"hˌaɪpɚnətɹˈiːmiə"],["hyperparathyroidism",0,0,"hˌaɪpɚpˌæɹəθˈaɪɹɔɪdɪzəm"],["hyperphosphatemia",0,0,"hˌaɪpɚfˌɑːsfətˈiːmiə"],["hypertriglyceridemia",0,0,"hˌaɪpɚtɹaɪɡlˌɪsɚɹədˈiːmiə"],["hyperuricemia",0,0,"hˌaɪpɚjˌʊɹɪsˈiːmiə"],["hypervolemic",0,0,"hˌaɪpɚvoʊlˈiːmɪk"],["hypoalbuminemia",0,0,"hˌaɪpoʊælbjˌuːmɪnˈiːmiə"],["hypocalcemia",0,0,"hˌaɪpəkælsˈiːmiə"],["hypokalemia",0,0,"hˌaɪpoʊkəlˈiːmiə"],["hypokalemic",0,0,"hˌaɪpoʊkəlˈiːmɪk"],["hyponatremia",0,0,"hˌaɪpoʊnətɹˈiːmiə"],["hyponatremic",0,0,"hˌaɪpoʊnətɹˈiːmɪk"],["hypoparathyroidism",0,0,"hˌaɪpəpˌæɹəθˈaɪɹɔɪdɪzəm"],["hypophosphatemia",0,0,"hˌaɪpoʊfˌɑːsfətˈiːmiə"],["hypothyroidism",0,0,"hˌaɪpəθˈaɪɹɔɪdɪzəm"],["hypovolemic",0,0,"hˌaɪpoʊvoʊlˈiːmɪk"],["ibuprofen",0,0,"ˈaɪbjuːpɹˌoʊfɛn"],["icodextrin",0,0,"ˌaɪkoʊdˈɛkstɹɪn"],["ifosfamide",0,0,"aɪfˈɑːsfəmˌaɪd"],["IgA",3,"I.G.A","ˌaɪdʒˌiːˈeɪ"],["IgG",3,"I.G.G","ˌaɪdʒˌiːdʒˈiː"],["IgG4",3,"I.G.G 4","ˌaɪdʒˌiːdʒˈiː fˈɔːɹ"],["IgM",3,"I.G.M","ˌaɪdʒˌiːˈɛm"],["ileostomy",0,0,"ˌɪliˈɑːstəmi"],["ileum",0,0,"ˈɪliəm"],["ileus",0,0,"ˈɪliəs"],["imipenem",0,0,"ˌɪmɪpˈɛnəm"],["immunoglobulin",0,0,"ˌɪmjʊnoʊɡlˈɑːbjʊlɪn"],["impetigo",0,0,"ˌɪmpɪtˈaɪɡoʊ"],["incontinence",0,0,"ɪnkˈɑːntɪnəns"],["indomethacin",0,0,"ˌɪndoʊmˈɛθəsɪn"],["intradialytic",0,0,"ˌɪntɹədˌaɪəlˈɪɾɪk"],["iohexol",0,0,"ˌaɪoʊhˈɛksɔːl"],["ipilimumab",0,0,"ˌɪpɪlˈɪmjʊmˌæb"],["irbesartan",0,0,"ˌɜːbəsˈɑːɹtən"],["isoniazid",0,0,"ˌaɪsoʊnˈaɪəzɪd"],["itraconazole",0,0,"ˌɪtɹəkˈɑːnəzoʊl"],["juxtaglomerular",0,0,"dʒˌʌkstəɡloʊmˈɛɹjʊlɚ"],["ketoacidosis",0,0,"kˌiːtoʊˌæsɪdˈoʊsɪs"],["ketoconazole",0,0,"kˌiːtoʊkˈɑːnəzoʊl"],["Kt/V",3,"K T over V",0,"K T over V"],["lacosamide",0,0,"ləkˈoʊsəmaɪd"],["lactulose",0,0,"lˈæktjuːloʊs"],["lamotrigine",0,0,"ləmˈɑːtɹɪdʒiːn"],["laparotomy",0,0,"lˌæpəɹˈɑːtəmi"],["leflunomide",0,0,"lˌɛflˈuːnəmˌaɪd"],["leukocytosis",0,0,"lˌuːkəsaɪtˈoʊsɪs"],["leukopenia",0,"loo-koh-pee-nee-ah","lˌuːkəpˈiːniə"],["leuprolide",0,0,"luːpɹˈoʊlaɪd"],["levodopa",0,0,"lˌɛvoʊdˈoʊpə"],["levofloxacin",0,0,"lˌɛvoʊflˈɑːksəsɪn"],["levothyroxine",0,0,"lˌiːvoʊθaɪɹˈɑːksiːn"],["linagliptin",0,0,"lˌɪnəɡlˈɪptɪn"],["linezolid",0,"li-nez-o-lid","lɪnˈɛzəlɪd"],["liraglutide",0,"lir-ah-gloo-tide","lˌɪɹəɡlˈuːtaɪd"],["lisinopril",0,"ly-sin-oh-pril","laɪsˈɪnəpɹɪl"],["loperamide",0,0,"loʊpˈɛɹəmaɪd"],["loratadine",0,0,"lɔːɹˈætədˌiːn"],["losartan",0,0,"loʊsˈɑːɹtən"],["lymphopenia",0,0,"lˌɪmfəpˈiːniə"],["medulla",0,0,"mədˈʌlə"],["melena",0,0,"məlˈiːnə"],["meloxicam",0,0,"məlˈɑːksɪkæm"],["membranous",0,0,"mˈɛmbɹənəs"],["meniscus",0,0,"mənˈɪskəs"],["mepolizumab",0,0,"mˌɛpəlˈɪzjʊmˌæb"],["mEq/L",3,"milliequivalents per liter",0,"milliequivalents per liter"],["meropenem",0,0,"mˌɛɹoʊpˈɛnəm"],["mesangial",0,0,"mɛsˈændʒiəl"],["mesangium",0,0,"mɛsˈændʒiəm"],["mesothelium",0,0,"mˌɛzoʊθˈiːliəm"],["metformin",0,0,"mɛtfˈɔːɹmɪn"],["methotrexate",0,0,"mˌɛθətɹˈɛkseɪt"],["methylprednisolone",0,0,"mˌɛθəlpɹɛdnˈɪsəlˌoʊn"],["metoclopramide",0,0,"mˌɛtoʊklˈoʊpɹəmaɪd"],["metolazone",0,0,"mɛtˈoʊləzˌoʊn"],["metoprolol",0,0,"mətˈoʊpɹəlɔːl"],["metronidazole",0,0,"mˌɛtɹənˈaɪdəzoʊl"],["mg/dL",3,"milligrams per deciliter",0,"milligrams per deciliter"],["mg/g",3,"milligrams per gram",0,"milligrams per gram"],["mg/mmol",3,"milligrams per millimole",0,"milligrams per millimole"],["microvilli",0,0,"mˌaɪkɹoʊvˈɪlaɪ"],["minocycline",0,0,"mˌɪnoʊsˈaɪkliːn"],["mirabegron",0,0,"mɪɹˈæbəɡɹˌɑːn"],["mirtazapine",0,"mir-taz-a-peen","mɪɹtˈæzəpin"],["mL/min",3,"milliliters per minute",0,"milliliters per minute"],["mL/min/1.73 m2",3,"milliliters per minute per 1.73 square meters",0,"milliliters per minute per 1.73 square meters"],["mL/min/1.73 m²",3,"milliliters per minute per 1.73 square meters",0,"milliliters per minute per 1.73 square meters"],["mmol/L",3,"millimoles per liter",0,"millimoles per liter"],["modafinil",0,0,"moʊdˈæfɪnɪl"],["moxifloxacin",0,0,"mˌɑːksɪflˈɑːksəsɪn"],["mycophenolate",0,0,"mˌaɪkoʊfˈɛnəlˌeɪt"],["myocarditis",0,0,"mˌaɪoʊkɑːɹdˈaɪtɪs"],["myocardium",0,0,"mˌaɪoʊkˈɑːɹdiəm"],["myoclonus",0,0,"maɪˈɑːklənəs"],["myxedema",0,0,"mˌɪksədˈiːmə"],["naloxone",0,0,"nəlˈɑːksoʊn"],["naproxen",0,"nah-prok-sen","nəpɹˈɑːksən"],["natriuresis",0,0,"nˌeɪtɹɪjʊɹˈiːsɪs"],["natriuretic",0,0,"nˌeɪtɹɪjʊɹˈɛɾɪk"],["nephrectomy",0,0,"nəfɹˈɛktəmi"],["nephritic",0,0,"nɪfɹˈɪɾɪk"],["nephritis",0,0,"nəfɹˈaɪtɪs"],["nephrolithiasis",0,0,"nˌɛfɹoʊlɪθˈaɪəsɪs"],["nephrostomy",0,0,"nəfɹˈɑːstəmi"],["nephrotic",0,0,"nɪfɹˈɑːɾɪk"],["neutropenia",0,0,"nˌuːtɹəpˈiːniə"],["ng/mL",3,"nanograms per milliliter",0,"nanograms per milliliter"],["nicardipine",0,0,"naɪkˈɑːɹdɪpˌiːn"],["nifedipine",0,0,"naɪfˈɛdɪpˌiːn"],["nitrofurantoin",0,0,"nˌaɪtɹoʊfjʊɹˈæntɔɪn"],["nitroglycerin",0,0,"nˌaɪtɹəɡlˈɪsɚɹɪn"],["nivolumab",0,0,"nɪvˈɑːljʊmæb"],["nocturia",0,0,"nɑːktˈʊɹiə"],["nodule",0,0,"nˈɑːdjuːl"],["nystagmus",0,0,"nɪstˈæɡməs"],["ocrelizumab",0,0,"ˌɑːkɹɪlˈɪzʊmæb"],["omeprazole",0,0,"oʊmˈɛpɹəzoʊl"],["ondansetron",0,"on-dan-seh-tron","ɑːndˈænsətɹɑːn"],["oseltamivir",0,"oh-sel-tam-ih-veer","ˌoʊsɛltˈæmɪvɪɹ"],["osteoarthritis",0,0,"ˌɑːstioʊɑːɹθɹˈaɪtɪs"],["osteodystrophy",0,0,"ˌɑːstioʊdˈɪstɹəfi"],["osteomyelitis",0,0,"ˌɑːstioʊmˌaɪəlˈaɪtɪs"],["oxcarbazepine",0,"oks-kar-baz-eh-peen","ˌɑːkskɑːɹbˈæzəpiːn"],["paclitaxel",0,"pak-li-taks-el","pˌæklɪtˈæksɛl"],["pancreatitis",0,0,"pˌæŋkɹiətˈaɪtɪs"],["pantoprazole",0,"pan-toh-prah-zole","pæntˈoʊpɹəzoʊl"],["papilla",0,0,"pəpˈɪlə"],["parathormone",0,0,"pˌæɹəθˈɔːɹmoʊn"],["parathyroid",0,0,"pˌæɹəθˈaɪɹɔɪd"],["parathyroidectomy",0,0,"pˌæɹəθˌaɪɹɔɪdˈɛktəmi"],["parenchyma",0,0,"pəɹˈɛŋkɪmə"],["paricalcitol",0,0,"pˌæɹɪkˈælsɪtˌɔːl"],["paroxetine",0,0,"pəɹˈɑːksətiːn"],["patiromer",0,0,"pətˈɪɹoʊmɚ"],["PD",1,"P.D"],["pembrolizumab",0,"pem-broh-liz-oo-mab","pˌɛmbɹoʊlˈɪzjuːmæb"],["pemetrexed",0,0,"pˌɛmɪtɹˈɛksɛd"],["peritoneal",0,0,"pˌɛɹɪtənˈiːəl"],["peritoneum",0,0,"pˌɛɹɪtənˈiːəm"],["petechiae",2,0,"pɪtˈiːkiˌaɪ"],["pg/mL",3,"picograms per milliliter",0,"picograms per milliliter"],["pheochromocytoma",0,0,"fˌiːoʊkɹˌoʊmoʊsaɪtˈoʊmə"],["phlebitis",0,0,"flɪbˈaɪtɪs"],["pioglitazone",0,0,"pˌaɪoʊɡlɪtˈæzoʊn"],["pitavastatin",0,0,"pˌɪtəvˈæstətɪn"],["pneumonia",0,0,"nuːmˈoʊnjə"],["pneumothorax",0,0,"nˌuːmoʊθˈɔːɹæks"],["polycythemia",0,0,"pˌɑːlɪsaɪθˈiːmiə"],["polyuria",0,0,"pˌɑːlijˈʊɹiə"],["posaconazole",0,0,"poʊsəkˈɑːnəzoʊl"],["pramipexole",0,"pram-i-pex-ole","pɹˌæmɪpˈɛksoʊl"],["prasugrel",0,0,"pɹˈæsʊɡɹɛl"],["pravastatin",0,"prav-va-stat-in"],["prednisolone",0,0,"pɹɛdnˈɪsəlˌoʊn"],["prednisone",0,0,"pɹˈɛdnɪsˌoʊn"],["pregabalin",0,"pree-gab-ah-lin","pɹiɡˈæbəlɪn"],["promethazine",0,0,"pɹoʊmˈɛθəziːn"],["proteinuria",0,0,"pɹˌoʊtiːnˈʊɹiə"],["pruritus",0,"proo-ry-tus","pɹʊɹˈaɪtəs"],["psoriasis",0,0,"səɹˈaɪəsɪs"],["purpura",0,0,"pˈɜːpjʊɹə"],["pyelonephritis",0,0,"pˌaɪəloʊnɪfɹˈaɪɾɪs"],["pyrazinamide",0,0,"pˌɪɹəzˈɪnəmaɪd"],["raloxifene",0,0,"ɹælˈɑːksɪfiːn"],["renin",0,0,"ɹˈiːnɪn"],["reperfusion",0,0,"ɹˌiːpɚfjˈuːʒən"],["retroperitoneum",0,0,"ɹˌɛtɹoʊpˌɛɹɪtənˈiːəm"],["rhabdomyolysis",0,0,"ɹˌæbdoʊmaɪˈɑːləsɪs"],["rifampin",0,0,"ɹˈɪfæmpɪn"],["risedronate",0,"rih-sed-ro-nate","ɹɪsˈɛdɹəneɪt"],["rituximab",0,0,"ɹɪtˈʌksɪmˌæb"],["rivaroxaban",0,0,"ɹˌɪvəɹˈɑːksəbæn"],["ropinirole",0,0,"ɹoʊpˈɪnəɹˌoʊl"],["rosuvastatin",0,0,"ɹoʊsˌuːvəstˈætɪn"],["roxadustat",0,0,"ɹˌɑːksədˈʌstæt"],["semaglutide",0,"sem-ah-gloo-tide","sˌɛməɡlˈuːtaɪd"],["sertraline",0,0,"sˈɜːtɹəliːn"],["sevelamer",0,0,"sɛvˈɛləmɚ"],["SGLT2",1,"S.G.L.T 2"],["sildenafil",0,"sil-den-uh-fil","sɪldˈɛnəfɪl"],["silodosin",0,0,"saɪlˈoʊdoʊsɪn"],["sinusoids",0,0,"sˈɪnjəsɔɪdz"],["sirolimus",0,0,"sɪɹˈoʊlɪməs"],["sitagliptin",0,"sit-ah-glip-tin","sˌɪtəɡlˈɪptɪn"],["sotalol",0,0,"sˈoʊtəlɔːl"],["sparsentan",0,0,"spɑːɹsˈɛntæn"],["spironolactone",0,0,"spˌaɪɹənoʊlˈæktoʊn"],["spKt/V",3,"single pool K T over V",0,"single pool K T over V"],["splenectomy",0,0,"splinˈɛktəmi"],["steatohepatitis",0,0,"stˌiːətoʊhˌɛpətˈaɪtɪs"],["steatosis",0,0,"stˌiːətˈoʊsɪs"],["stenosis",0,0,"stɪnˈoʊsɪs"],["stridor",0,"stry-dor","stɹˈaɪdɔːɹ"],["subarachnoid",0,0,"sˌʌbəɹˈæknɔɪd"],["subclavian",0,0,"sʌbklˈeɪviən"],["subdural",0,0,"sʌbdˈʊɹəl"],["sucroferric",0,0,"sˌuːkɹoʊfˈɛɹɪk"],["sulfasalazine",0,0,"sˌʌlfəsˈæləzˌiːn"],["syncopal",0,"sing-kuh-pul","sˈɪŋkəpəl"],["syncope",0,"sing-kuh-pee","sˈɪŋkəpi"],["tachycardia",0,0,"tˌækikˈɑːɹdiə"],["tacrolimus",0,0,"təkɹˈoʊlɪməs"],["tadalafil",0,0,"tədˈælɪfɪl"],["tamsulosin",0,0,"tæmsˈuːləsɪn"],["telmisartan",0,0,"tˌɛlmɪsˈɑːɹtən"],["tenofovir",0,0,"tɛnˈoʊfəvˌɪɹ"],["teriparatide",0,0,"tˌɛɹɪpˈæɹətaɪd"],["theophylline",0,0,"θiˈɑːfɪlɪn"],["thrombocytopenia",0,0,"θɹˌɑːmboʊsˌaɪtəpˈiːniə"],["thrombocytosis",0,0,"θɹˌɑːmboʊsaɪtˈoʊsɪs"],["thromboembolism",0,0,"θɹˌɑːmboʊˈɛmbəlɪzəm"],["thrombophilia",0,"throm-bo-fil-ee-ah","θɹˌɑːmboʊfˈɪliə"],["thrombophlebitis",0,0,"θɹˌɑːmboʊflɪbˈaɪtɪs"],["thrombosis",0,0,"θɹɑːmbˈoʊsɪs"],["ticagrelor",0,0,"taɪkˈæɡɹɛlɔːɹ"],["tirzepatide",0,0,"tɪɹzˈɛpətaɪd"],["tobramycin",0,0,"tˌoʊbɹəmˈaɪsɪn"],["tocilizumab",0,0,"tˌoʊsɪlˈɪzjʊmˌæb"],["tolvaptan",0,0,"tɑːlvˈæptæn"],["topiramate",0,0,"toʊpˈaɪɹəmeɪt"],["tramadol",0,0,"tɹˈæmədɔːl"],["triamterene",0,"try-am-ter-een","tɹaɪˈæmtɚˌiːn"],["tuberculosis",0,0,"tuːbˌɜːkjəlˈoʊsɪs"],["UACR",1,"U.A.C.R","jˌuːˌeɪsˌiːˈɑːɹ"],["ultrafiltrate",0,0,"ˌʌltɹəfˈɪltɹeɪt"],["ultrafiltration",0,0,"ˌʌltɹəfɪltɹˈeɪʃən"],["ultrasound",0,0,"ˈʌltɹəsaʊnd"],["UPCR",1,"U.P.C.R","jˌuːpˌiːsˌiːˈɑːɹ"],["uremic",0,0,"jʊɹˈiːmɪk"],["ureterolithiasis",0,0,"jʊɹˌɛtɚɹəlɪθˈaɪəsɪs"],["vagus",0,0,"vˈeɪɡəs"],["valacyclovir",0,0,"vˌæləsˈaɪkloʊvˌɪɹ"],["valproate",0,"val-pro-ate","vælpɹˈoʊeɪt"],["valsartan",0,0,"vælsˈɑːɹtən"],["vardenafil",0,0,"vɑːɹdˈɛnəfɪl"],["vasopressin",0,0,"vˌeɪzoʊpɹˈɛsɪn"],["verapamil",0,0,"vəɹˈæpəmɪl"],["vincristine",0,0,"vɪnkɹˈɪstiːn"],["viremia",0,0,"vaɪɹˈiːmiə"],["voriconazole",0,0,"vˌɔːɹɪkˈɑːnəzoʊl"],["zonisamide",0,"zoh-nis-ah-mide","zoʊnˈɪsəmaɪd"],["µmol/L",3,"micromoles per liter",0,"micromoles per liter"],["μmol/L",3,"micromoles per liter",0,"micromoles per liter"]]}};   // replaced at build time by the compact lexicon {v, langs:{en:[[term, flags, device, ipa, piperText]]}}

  var BOUND = "[\\p{L}\\p{N}]";
  function esc(s) { return s.replace(/[.*+?^${}()|[\]\\\/]/g, "\\$&"); }

  function compile(rows) {
    var byKey = {}, ci = [], cs = [];
    (rows || []).forEach(function (r) {
      var e = { term: r[0], cs: !!(r[1] & 1), noPl: !!(r[1] & 2), dev: r[2] || null, ipa: r[3] || null, ptext: r[4] || null };
      if (!e.dev && !e.ipa && !e.ptext) return;
      var key = e.cs ? e.term : e.term.toLowerCase();
      byKey[(e.cs ? "s:" : "i:") + key] = e;
      (e.cs ? cs : ci).push(e.term);
    });
    function rx(list, flags) {
      if (!list.length) return null;
      list.sort(function (a, b) { return b.length - a.length; });      // longest first: "hemodiafiltration" before "hemodia..."
      // (?<!letter|digit) term (plural/possessive)? (?!letter|digit)
      return new RegExp("(?<!" + BOUND + ")(" + list.map(esc).join("|") + ")((?:['’]s|s)?)(?!" + BOUND + ")", flags);
    }
    return { byKey: byKey, ci: rx(ci, "giu"), cs: rx(cs, "gu") };
  }

  var LANGS = {}, cur = null;
  function load(data) {
    LANGS = {}; cur = null;
    if (!data || typeof data !== "object" || !data.langs) return;
    Object.keys(data.langs).forEach(function (l) { LANGS[l] = compile(data.langs[l]); });
  }
  function lang() {
    if (cur) return cur;
    var l = "en";
    try { l = (document.documentElement.lang || "en").toLowerCase().split("-")[0]; } catch (e) {}
    return LANGS[l] || LANGS.en || null;
  }

  // Every dictionary hit in text, left to right, overlaps resolved in favor of the earlier (then longer) match.
  function hits(text, L) {
    var out = [];
    [L.cs, L.ci].forEach(function (re) {
      if (!re) return;
      re.lastIndex = 0;
      var m;
      while ((m = re.exec(text))) {
        var e = L.byKey[(re === L.cs ? "s:" : "i:") + (re === L.cs ? m[1] : m[1].toLowerCase())];
        if (!e) continue;
        var suf = m[2] || "";
        // a plural "s" only when the entry allows it and the word does not already end in s ("diuresis" + "s" is no word)
        if (/^s$/i.test(suf) && (e.noPl || /s$/i.test(e.term))) continue;   // "diuresiss": not ours
        out.push({ a: m.index, b: m.index + m[0].length, e: e, suf: suf });
      }
    });
    out.sort(function (x, y) { return x.a - y.a || (y.b - y.a) - (x.b - x.a); });
    var res = [], end = -1;
    out.forEach(function (h) { if (h.a >= end) { res.push(h); end = h.b; } });
    return res;
  }

  var VOICELESS = /(?:p|t|k|f|θ)$/;
  var SIBILANT = /(?:s|z|ʃ|ʒ|tʃ|dʒ)$/;
  function ipaSuffix(ipa, suf) {                                    // cat -> cats /s/, dog -> dogs /z/, dose -> doses /ᵻz/
    if (!suf) return ipa;
    var base = ipa.replace(/[ˈˌː]+$/, "");
    return ipa + (SIBILANT.test(base) ? "ᵻz" : VOICELESS.test(base) ? "s" : "z");
  }
  function textSuffix(t, suf) { return suf ? t + (suf.length > 1 ? "'s" : "s") : t; }

  function device(text) {
    var L = lang(); if (!L || !text) return text;
    var out = "", at = 0;
    hits(text, L).forEach(function (h) {
      if (!h.e.dev) return;
      out += text.slice(at, h.a) + textSuffix(h.e.dev, h.suf); at = h.b;
    });
    return at ? out + text.slice(at) : text;
  }

  function piper(text) {
    var L = lang(); if (!L || !text) return { text: text, segs: null };
    var segs = [], flat = "", at = 0, any = false;
    function plain(s) { if (!s) return; flat += s; if (segs.length && segs[segs.length - 1].t !== undefined && !segs[segs.length - 1].p) segs[segs.length - 1].t += s; else segs.push({ t: s }); }
    hits(text, L).forEach(function (h) {
      var e = h.e;
      if (!e.ipa && !e.ptext) return;
      plain(text.slice(at, h.a)); at = h.b; any = true;
      var fallback = e.ptext ? textSuffix(e.ptext, h.suf) : text.slice(h.a, h.b);
      if (e.ipa) { segs.push({ p: ipaSuffix(e.ipa, h.suf), t: fallback }); flat += fallback; }
      else plain(fallback);
    });
    if (!any) return { text: text, segs: null };
    plain(text.slice(at));
    var hasIpa = segs.some(function (s) { return s.p; });
    return { text: flat, segs: hasIpa ? segs : null };
  }

  load(typeof DATA === "object" ? DATA : (root && root.RCM_TTS_LEX) || null);
  var api = { load: load, device: device, piper: piper, setLang: function (l) { cur = LANGS[l] || null; }, size: function () {
    var n = 0; Object.keys(LANGS).forEach(function (l) { n += Object.keys(LANGS[l].byKey).length; }); return n; } };
  if (typeof module === "object" && module.exports) module.exports = api;
  if (root) root.RCMLex = api;
})(typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : this);

;
/* academy-listen.js — "Listen to this module" for Renal Care Academy pages (Nov 26 2026, Dr. Rivero).
 *
 * Reads a module aloud with the device's own voice (Web Speech API, through the vendored easy-speech wrapper,
 * which the build concatenates in front of this file). Free, no server, no audio files, works offline in Schola.
 * Built for learners who cannot or should not look at the screen: people with low vision and people driving.
 *   - one tap plays the whole module straight through (title, every section, figure descriptions, tables);
 *     the quiz and the "read next" links are not read
 *   - big, high-contrast controls: back a section, play/pause, forward a section, speed, voice, close
 *   - the paragraph being read is highlighted and kept in view (unless the reader is scrolling)
 *   - the screen is kept awake while playing (Screen Wake Lock), so playback does not stop when it would dim
 *   - the place is remembered per module (localStorage rcm-tts:<path>); speed and voice are remembered too
 *   - pause is implemented as stop-and-remember, because pause() is unreliable on Android
 * Source file: edit this, then run tools/academy/apply_listen.py (writes assets/academy-listen.<hash>.js).
 */
(function () {
  "use strict";
  var ES = window.EasySpeech;
  if (!ES || !("speechSynthesis" in window) || !document.querySelector("main")) return;

  var PATH = location.pathname.replace(/\.html$/, "");
  var K_FIGS = "rcm-tts-figs", figBtn = null;   // "0" = do not pause for figures (default: pause)
  // Content guides use this player too (Dr. Rivero, Nov 29 2026): English only, the place kept per audience view.
  var GUIDE = /\/guides\//.test(location.pathname), WORD = GUIDE ? "guide" : "module";
  function syncBarHeight() {
    if (ui && !ui.hidden) document.documentElement.style.setProperty('--rcm-tts-h', ui.offsetHeight + 'px');
  }
  window.addEventListener('resize', syncBarHeight);
  function posKey() { return "rcm-tts:" + PATH + (GUIDE && document.body.classList.contains("physician-mode") ? "#clinicians" : ""); }
  var K_RATE = "rcm-tts-rate", K_VOICE = "rcm-tts-voice";
  var RATES = [0.8, 1, 1.15, 1.3, 1.5, 1.75, 2];
  var SKIP_SECTIONS = { quiz: 1, reading: 1, sim: 1 };   // sim = interactive case (needs the screen)
  var reduceMotion = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  function ls(k, v) { try { if (v === undefined) return localStorage.getItem(k); if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { return null; } }

  /* ---------- text: what to read ---------- */
  var BLOCK = "h1,h2,h3,h4,p,li,figcaption,tr,dt,dd,blockquote", LEAF = "p,li,figcaption,tr,dt,dd,blockquote";
  var UNIT = [
    [/(\d)\s?mL\/min\/1\.73\s?m(?:²|2)(?![\w²])/g, "$1 milliliters per minute per 1.73 square meters"],
    [/(\d)\s?mL\/min\b/g, "$1 milliliters per minute"], [/(\d)\s?mL\/h\b/g, "$1 milliliters per hour"],
    [/(\d)\s?mL\b/g, "$1 milliliters"], [/(\d)\s?mg\/dL\b/g, "$1 milligrams per deciliter"],
    [/(\d)\s?mmol\/L\b/g, "$1 millimoles per liter"], [/(\d)\s?mEq\/L\b/g, "$1 milliequivalents per liter"],
    [/(\d)\s?g\/dL\b/g, "$1 grams per deciliter"], [/(\d)\s?g\/L\b/g, "$1 grams per liter"],
    [/(\d)\s?mg\b/g, "$1 milligrams"], [/(\d)\s?kg\b/g, "$1 kilograms"], [/(\d)\s?mmHg\b/g, "$1 millimeters of mercury"],
    [/(\d)\s?°C\b/g, "$1 degrees Celsius"], [/(\d)\s?%/g, "$1 percent"]
  ];
  function speakable(s) {
    s = s.replace(/\[\d+(?:[,–-]\s*\d+)*\]/g, "")                // citation markers [3] [2,4]
      .replace(/(\d)\s*[–—-]\s*(\d)/g, "$1 to $2")               // 4–6 -> 4 to 6
      .replace(/\be\.g\.,?/gi, "for example,").replace(/\bi\.e\.,?/gi, "that is,").replace(/\bvs\.?(?=\s)/gi, "versus")
      .replace(/≥/g, " greater than or equal to ").replace(/≤/g, " less than or equal to ")
      .replace(/\s>\s/g, " greater than ").replace(/\s<\s/g, " less than ")
      .replace(/→|⇒/g, " to ").replace(/×/g, " times ").replace(/±/g, " plus or minus ")
      .replace(/[µμ]g\b/g, " micrograms").replace(/·|•|&middot;/g, ", ").replace(/[“”]/g, '"').replace(/[‘’]/g, "'");
    UNIT.forEach(function (u) { s = s.replace(u[0], u[1]); });
    return s.replace(/\s+([,.;:!?])/g, "$1").replace(/\s+/g, " ").trim();
  }
  /* Medical pronunciation dictionary (Dec 4 2026, Dr. Rivero: "syncope" was read wrong). assets/tts-lexicon.js, bundled
     in front of this file with the data written in, changes only what is SPOKEN, at the moment a sentence is spoken:
     items[].parts, the sentence spans and the highlights stay as they are, so the highlight still lines up. */
  var LEX = window.RCMLex || null;
  function sayDevice(t) { try { return LEX ? LEX.device(t) : t; } catch (e) { return t; } }
  function sayPiper(t) { try { return LEX ? LEX.piper(t) : { text: t, segs: null }; } catch (e) { return { text: t, segs: null }; } }
  function firstVisible(sel) { var l = document.querySelectorAll(sel); for (var i = 0; i < l.length; i++) if (visible(l[i])) return l[i]; return l[0] || null; }
  function visible(el) { return el.getClientRects().length > 0 && !el.closest(".lang-hidden,[hidden],[aria-hidden='true']"); }
  var EXCL = "button,svg,sup,script,style,.nc-cite,.rcn-bm,.rcm-tts-ui,.rcm-sk-ui,[aria-hidden='true'],.lang-hidden,input,select,textarea";
  // A box's own words: its text nodes and inline children, without nested blocks (those are read on their own).
  // A box label such as "In plain words" is followed by a pause.
  function boxText(el) {
    var direct = false;
    for (var n = el.firstChild; n; n = n.nextSibling) if (n.nodeType === 3 && n.nodeValue.trim()) { direct = true; break; }
    if (!direct) return "";
    var c = el.cloneNode(true);
    c.querySelectorAll(EXCL + ",div,p,ul,ol,li,table,figure,h1,h2,h3,h4,h5,h6,dl,blockquote,details").forEach(function (n) { n.remove(); });
    var lead = c.firstElementChild;                                  // a bold term at the start ("Incentive" + its definition)
    if (lead && /^(B|STRONG)$/.test(lead.tagName) && !(c.firstChild.nodeType === 3 && c.firstChild.nodeValue.trim())) lead.classList.add("tc-lab");
    c.querySelectorAll(".tc-lab").forEach(function (n) { if (!/[.:!?]\s*$/.test(n.textContent)) n.appendChild(document.createTextNode(". ")); else n.appendChild(document.createTextNode(" ")); });
    return (c.textContent || "").replace(/\s+/g, " ").trim();
  }
  function cleanText(el) {
    var c = el.cloneNode(true);
    c.querySelectorAll(EXCL).forEach(function (n) { n.remove(); });
    return (c.textContent || "").replace(/\s+/g, " ").trim();
  }
  // Live text of an element with a map from each character back to its DOM text node, so a spoken sentence or
  // word can be highlighted in place (CSS Custom Highlight API: no change to the page's markup).
  function textMap(el) {
    var str = "", map = [], space = true;
    var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, { acceptNode: function (n) {
      var p = n.parentElement; return p && p !== el && p.closest(EXCL) && el.contains(p.closest(EXCL)) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT; } });
    for (var n = w.nextNode(); n; n = w.nextNode()) {
      var t = n.nodeValue;
      for (var i = 0; i < t.length; i++) {
        if (/\s/.test(t[i])) { if (!space) { str += " "; map.push([n, i]); space = true; } }
        else { str += t[i]; map.push([n, i]); space = false; }
      }
    }
    if (str.endsWith(" ")) { str = str.slice(0, -1); map.pop(); }
    return { str: str, map: map };
  }
  function rangeOf(m, a, b) {
    if (!m || a < 0 || b <= a || b > m.map.length) return null;
    var r = document.createRange(), s0 = m.map[a], s1 = m.map[b - 1];
    try { r.setStart(s0[0], s0[1]); r.setEnd(s1[0], s1[1] + 1); } catch (e) { return null; }
    return r;
  }
  function tableRowText(tr) {
    var table = tr.closest("table"), cells = Array.prototype.slice.call(tr.children);
    if (!cells.length || tr.closest("thead") || cells.every(function (c) { return c.tagName === "TH"; }) && tr === table.rows[0]) return "";
    var head = table.tHead && table.tHead.rows[0] || (table.rows[0] && Array.prototype.every.call(table.rows[0].cells, function (c) { return c.tagName === "TH"; }) ? table.rows[0] : null);
    var hs = head ? Array.prototype.map.call(head.cells, cleanText) : [];
    return cells.map(function (c, i) { var t = cleanText(c); return t ? (hs[i] && i > 0 ? hs[i] + ": " : "") + t : ""; })
      .filter(Boolean).join(". ");
  }
  function chunks(text) {                                         // sentences, at most ~220 characters each
    var out = [], parts = text.split(/(?<=[.!?:;])(?<!\b(?:Mr|Mrs|Ms|Dr|Sr|Jr|St|Sta|Sto|Engr|Atty|Prof|vs|No|Fig|e\.g|i\.e|approx)\.)\s+(?=["(]?[A-Z0-9])/);
    parts.forEach(function (p) {
      while (p.length > 240) {
        var cut = p.lastIndexOf(", ", 220); if (cut < 80) cut = p.lastIndexOf(" ", 220); if (cut < 40) cut = 220;
        out.push(p.slice(0, cut + 1)); p = p.slice(cut + 1).trim();
      }
      if (p) out.push(p);
    });
    return out;
  }

  var items = [], sections = [];                                  // items: {el, sec, parts[]}
  function build() {
    items = []; sections = [];
    var h1 = firstVisible(".hero h1, h1");
    if (h1) items.push({ el: h1, sec: -1, parts: chunks(speakable(cleanText(h1))) });
    // Dr. Rivero (Nov 28 2026): the module subtitle under the title was skipped; read it right after the title.
    var sub = firstVisible(".hero .hero-sub, .hero .hero-tagline");
    if (sub && visible(sub)) {
      var st = speakable(cleanText(sub));
      if (st.length > 1) items.push({ el: sub, sec: -1, parts: chunks(/[.!?:]$/.test(st) ? st : st + ".") });
    }
    var main = document.querySelector("main");
    // Boxes between the title and the first section (the course note at the top of every module) are read as part of the introduction.
    document.querySelectorAll(".alert, .intro-callout, .callout").forEach(function (box) {
      if (main.contains(box) || box.closest("header,nav,footer,.hero,.rcm-tts-ui") || !visible(box) ||
          !(box.compareDocumentPosition(main) & Node.DOCUMENT_POSITION_FOLLOWING)) return;
      box.querySelectorAll("h3,h4,p,li").forEach(function (el) {
        if (!visible(el) || el.querySelector("p,li")) return;
        var t = speakable(cleanText(el));
        if (t.length > 1) items.push({ el: el, sec: -1, parts: chunks(t) });
      });
    });
    main.querySelectorAll("section.section").forEach(function (sec) {
      if (SKIP_SECTIONS[sec.id] || !visible(sec)) {
        if (sec.id === "sim") items.push({ el: sec.querySelector("h2") || sec, sec: sections.length - 1, note: 1,
          parts: ["This module has an interactive case here. Try it on screen when it is safe to do so."] });
        if (sec.id === "quiz") items.push({ el: sec.querySelector("h2") || sec, sec: sections.length - 1, note: 1,
          parts: ["This module ends with a short quiz. Open it on screen when it is safe to do so. End of module."] });
        return;
      }
      var h2 = sec.querySelector("h2");
      sections.push({ el: sec, title: h2 ? cleanText(h2) : "", first: items.length });
      var si = sections.length - 1;
      sec.querySelectorAll(BLOCK + ",div").forEach(function (el) {
        if (!visible(el) || el.closest("form,fieldset,.nc-nextprev,.calc-cards-wrap,.section-tag,.nc-cite,.rcm-tts-ui,.rcm-sk-ui")) return;
        var tag = el.tagName, text;
        if (tag === "DIV") {                                         // boxes ("In plain words", key points, cards) keep text in the div itself
          if (el.closest(LEAF + ",figcaption,tr,.nc-rat") || !boxText(el)) return;
          text = speakable(boxText(el));
          if (text.length > 1) items.push({ el: el, sec: si, parts: chunks(text) });
          return;
        }
        if (tag === "DT") return;                                    // read with its dd ("What you see: ...")
        if (tag === "TR") text = tableRowText(el);
        else if (tag === "FIGCAPTION") { var d = el.querySelector(".fig-desc"); text = d ? cleanText(d) : cleanText(el); if (text && !/^fig(?:ure)?\.?\s*\d/i.test(text)) text = "Figure. " + text; }   // "Figure 2. ..." already says it
        else {
          if (el.closest("figcaption,tr") || el.querySelector(LEAF)) return; // read leaves only
          text = cleanText(el);
        }
        if (tag === "TR" || tag === "FIGCAPTION") {                 // composite text: paragraph highlight only
          text = speakable(text || "");
          if (text.length > 1) {
            var it2 = { el: el, sec: si, parts: chunks(text) };
            var fimg = tag === "FIGCAPTION" && el.closest("figure") && el.closest("figure").querySelector("img");
            if (fimg) it2.fig = fimg;                                    // Dr. Rivero (Nov 28 2026): zoom first, read the description while it shows
            items.push(it2);
          }
          return;
        }
        var m = textMap(el);
        if (m.str !== text) m = null;                               // map must match what is read, else no in-text highlight
        var label = "";
        if (/^H[234]$/.test(tag)) {                                  // the small section label above a heading ("Start here")
          var tagEl = el.previousElementSibling;
          if (tagEl && tagEl.classList.contains("section-tag") && visible(tagEl)) {
            label = cleanText(tagEl);
            if (label && !/[.:!?]$/.test(label)) label += ".";
          }
        }
        if (tag === "DD") {                                          // the card label before it, e.g. "What to do"
          var dt = el.previousElementSibling;
          while (dt && dt.tagName !== "DT") dt = dt.previousElementSibling;
          if (dt && visible(dt)) { label = cleanText(dt); if (label && !/[.:!?]$/.test(label)) label += ":"; }
        }
        var raw = chunks(text), parts = [], spans = [], at = 0;
        raw.forEach(function (r) {
          var a = m ? m.str.indexOf(r, at) : -1;
          if (a >= 0) at = a + r.length;
          var say = speakable(r);
          if (label && !parts.length) { say = speakable(label) + " " + say; label = ""; }
          if (say.length > 1 && !/[.!?:;,"')]$/.test(say)) say += ".";   // a fragment without end punctuation ("The 10:00 ride")
          if (say.length > 1) { parts.push(say); spans.push(a >= 0 ? { a: a, b: a + r.length, same: say === r.trim() } : null); }
        });
        if (parts.length) items.push({ el: el, sec: si, parts: parts, spans: spans, map: m });
      });
    });
    if (!items.some(function (it) { return it.note; })) items.push({ el: null, sec: sections.length - 1, note: 1, parts: ["End of the " + WORD + "."] });
    if (slides) items = items.filter(function (it) { return it.fig; });   // only the pictures, each with its description
  }

  /* ---------- player state ---------- */
  var idx = 0, part = 0, playing = false, token = 0, voice = null, rate = parseFloat(ls(K_RATE)) || 1, ready = null, wake = null;
  var lastUserScroll = 0, ui = null, statusEl, secEl, playBtn, rateBtn, voiceSel;
  ["wheel", "touchmove", "keydown"].forEach(function (ev) { window.addEventListener(ev, function (e) { if (ev !== "keydown" || /Arrow|Page|Home|End|Space/.test(e.code || "")) lastUserScroll = Date.now(); }, { passive: true }); });

  // Apple puts the voice quality in the voiceURI (com.apple.voice.premium.en-US.Ava); names are often just "Ava".
  function tier(v) {
    var k = (v.voiceURI || "") + " " + v.name;
    return /premium/i.test(k) ? "Premium" : /enhanced/i.test(k) ? "Enhanced" : "";
  }
  var REGION = { US: "US", GB: "UK", AU: "Australia", IN: "India", IE: "Ireland", ZA: "South Africa", PH: "Philippines",
    NZ: "New Zealand", SG: "Singapore", CA: "Canada", "GB-SCT": "Scotland" };
  function voiceLabel(v) {
    var name = v.name.replace(/\s*\((?:premium|enhanced|compact)\)\s*/ig, " ").replace(/\s+/g, " ").trim();
    var m = /^en[-_]([A-Za-z-]+)/.exec(v.lang || ""), reg = m ? (REGION[m[1].toUpperCase()] || m[1].toUpperCase()) : "";
    var t = tier(v);
    return name + (t ? " \u00b7 " + t : "") + (reg && name.indexOf(reg) < 0 ? " (" + reg + ")" : "");
  }
  function init() {
    if (!ready) ready = ES.init({ maxTimeout: 5000, interval: 250, quiet: true }).catch(function () { return false; }).then(function () {
      var all = []; try { all = ES.voices() || []; } catch (e) {}
      var vs = all.filter(function (v) { return /^en([-_]|$)/i.test(v.lang); });
      var score = function (v) { var t = tier(v); return (t === "Premium" ? 8 : t === "Enhanced" ? 6 : /natural|neural|siri|google/i.test(v.name) ? 4 : 0) + (/en[-_](US|PH)/i.test(v.lang) ? 2 : 0) + (v.localService ? 1 : 0); };
      vs.sort(function (a, b) { return score(b) - score(a) || a.name.localeCompare(b.name); });
      // Dr. Rivero (Nov 26 2026): the menu offers only the two natural voices. The device's single best English
      // voice is kept as a hidden fallback: used when the learner declines the download, the download fails, or
      // the browser cannot run the natural voice.
      vs = vs.slice(0, 1);
      var saved = ls(K_VOICE);
      if (saved && saved.indexOf("piper:") === 0 && naturalVoice(saved.slice(6))) natural = saved.slice(6);
      else if (canNatural() && !ls(K_NO_DL)) natural = NATURAL[0].key;            // default: Lessac
      voice = vs.filter(function (v) { return v.voiceURI === saved || v.name === saved; })[0] || vs[0] || null;
      return vs;
    });
    return ready;
  }

  function mark(jump) {                                            // jump: Play / Resume pressed, so go to the place now
    document.querySelectorAll(".rcm-tts-cur").forEach(function (n) { n.classList.remove("rcm-tts-cur"); });
    var it = items[idx]; if (!it || !it.el) return;
    it.el.classList.add("rcm-tts-cur");
    if (jump || Date.now() - lastUserScroll > 6000) {
      var r = it.el.getBoundingClientRect(), vh = innerHeight;
      if (jump || r.top < 70 || r.bottom > vh - 130) it.el.scrollIntoView({ block: "center", behavior: jump || reduceMotion ? "auto" : "smooth" });
    }
    var s = sections[it.sec];
    if (slides) { if (secEl) secEl.textContent = "Figure slideshow: " + (idx + 1) + " of " + items.length; return; }
    if (secEl) secEl.textContent = it.sec < 0 ? "Introduction" : (s ? "Section " + (it.sec + 1) + " of " + sections.length + ": " + s.title : "");
  }
  var HL = window.CSS && CSS.highlights && window.Highlight ? CSS.highlights : null;
  function hl(name, range) { if (!HL) return; if (range) HL.set(name, new Highlight(range)); else HL.delete(name); }
  function hlSentence() {
    var it = items[idx], sp = it && it.spans && it.spans[part];
    hl("rcm-tts-sent", sp ? rangeOf(it.map, sp.a, sp.b) : null);
  }
  var slides = false;                                               // Figure slideshow mode (Dr. Rivero, Nov 27 2026)
  function save() { if (slides) return; ls(posKey(), JSON.stringify({ i: idx, t: Date.now() })); }


  /* ---------- Natural voice (Piper, on device) ---------- */
  // The voice model downloads once from Hugging Face (rhasspy/piper-voices, MIT) and is kept in Cache Storage; the
  // engine (ONNX Runtime Web) and the espeak-ng phonemizer come from jsDelivr (exact npm copies). Synthesis runs in a
  // Web Worker (assets/academy-piper-worker.js); audio plays through an <audio> element, which also gives lock-screen
  // controls through the Media Session API.
  var HF = "https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0/en/en_US/";
  var JSD = "https://cdn.jsdelivr.net/npm/";
  var NATURAL = [
    { key: "lessac", label: "Lessac (female)", model: HF + "lessac/medium/en_US-lessac-medium.onnx" },
    { key: "ryan", label: "Ryan (male)", model: HF + "ryan/medium/en_US-ryan-medium.onnx" }
  ];
  var PCFG = window.RCM_PIPER_CFG || {
    ortUrl: JSD + "onnxruntime-web@1.18.0/dist/ort.wasm.min.js",
    ortWasmBase: JSD + "onnxruntime-web@1.18.0/dist/",
    phonemizeBase: JSD + "@diffusionstudio/piper-wasm@1.0.0/build/piper_phonemize"
  };
  var WORKER_URL = "/assets/academy-piper-worker.bce5655d15.js";
  var K_NO_DL = "rcm-tts-no-download";            // the learner declined the download: device voice until they pick one
  function canNatural() { return !!(window.Worker && window.WebAssembly && window.caches && WORKER_URL.indexOf("__") !== 0); }
  var K_NATURAL_OK = "rcm-tts-natural-ok";        // set once a natural voice has finished downloading
  var natural = null, worker = null, workerKey = null, workerReady = null, wid = 0, waits = {}, cache = {};
  var aud = null, audKey = null, raf = 0;
  var SILENT = "data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQAAAAA=";

  function naturalVoice(key) { return NATURAL.filter(function (n) { return n.key === key; })[0] || null; }
  function audioEl() {
    if (!aud) {
      aud = new Audio(); aud.preload = "auto"; aud.setAttribute("playsinline", "");
      try { aud.preservesPitch = true; aud.webkitPreservesPitch = true; } catch (e) {}
      aud.addEventListener("ended", function () { if (!natural || !playing || aud.src === SILENT) return; cancelAnimationFrame(raf); fails = 0; part++; speakNext(); });
    }
    return aud;
  }
  function unlockAudio() {                         // must run inside the tap: iOS only lets a tapped element play later
    var a = audioEl();
    if (!a.src || a.src === SILENT) { a.src = SILENT; a.play().catch(function () {}); }
  }
  function startEngine(key) {
    var nv = naturalVoice(key);
    if (!nv) return Promise.reject(new Error("unknown voice"));
    if (worker && workerKey === key && workerReady) return workerReady;
    if (worker) { worker.terminate(); worker = null; }
    cache = {}; waits = {};
    workerKey = key;
    worker = new Worker(WORKER_URL);
    workerReady = new Promise(function (resolve, reject) {
      worker.onmessage = function (e) {
        var m = e.data || {};
        if (m.type === "progress") {
          if (m.label === "preparing") status("Preparing the natural voice…");
          else if (m.label === "voice" && m.total) status("Downloading natural voice… " + Math.round(100 * m.loaded / m.total) + "% (one time only)");
        } else if (m.type === "ready") { ls(K_NATURAL_OK, "1"); resolve(); }
        else if (m.type === "audio") { var w = waits[m.id]; if (w) { delete waits[m.id]; w.ok(m); } }
        else if (m.type === "error") {
          if (m.stage === "init") reject(new Error(m.message));
          else { var w2 = waits[m.id]; if (w2) { delete waits[m.id]; w2.fail(new Error(m.message)); } }
        }
      };
      worker.onerror = function (e) { reject(new Error(e.message || "worker failed")); };
      worker.postMessage({ type: "init", cfg: { ortUrl: PCFG.ortUrl, ortWasmBase: PCFG.ortWasmBase, phonemizeBase: PCFG.phonemizeBase,
        model: (PCFG.voices && PCFG.voices[key] || nv.model), config: (PCFG.voices && PCFG.voices[key + ".json"]) || nv.model + ".json" } });
    });
    workerReady.catch(function () { if (worker) worker.terminate(); worker = null; workerReady = null; workerKey = null; });
    return workerReady;
  }
  function wav(pcm, rate) {                         // Float32 PCM -> 16-bit mono WAV blob
    var n = pcm.length, buf = new ArrayBuffer(44 + n * 2), v = new DataView(buf), o = 44;
    function str(at, t) { for (var i = 0; i < t.length; i++) v.setUint8(at + i, t.charCodeAt(i)); }
    str(0, "RIFF"); v.setUint32(4, 36 + n * 2, true); str(8, "WAVE"); str(12, "fmt "); v.setUint32(16, 16, true);
    v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, rate, true); v.setUint32(28, rate * 2, true);
    v.setUint16(32, 2, true); v.setUint16(34, 16, true); str(36, "data"); v.setUint32(40, n * 2, true);
    for (var i = 0; i < n; i++, o += 2) { var x = Math.max(-1, Math.min(1, pcm[i])); v.setInt16(o, x < 0 ? x * 0x8000 : x * 0x7fff, true); }
    return new Blob([buf], { type: "audio/wav" });
  }
  function synthAt(i, p) {                         // promise of an object URL for sentence p of item i (cached)
    var k = i + ":" + p;
    if (cache[k]) return cache[k];
    var it = items[i]; if (!it || !it.parts[p]) return Promise.reject(new Error("nothing to read"));
    var id = ++wid;
    cache[k] = new Promise(function (ok, fail) {
      waits[id] = { ok: function (m) { ok(URL.createObjectURL(wav(m.pcm, m.rate))); }, fail: fail };
      var said = sayPiper(it.parts[p]);                 // dictionary words go to the voice as phonemes (segs)
      worker.postMessage({ type: "synth", id: id, text: said.text, segs: said.segs });
    });
    return cache[k];
  }
  function nextPos(i, p, n) {                      // the n-th sentence after (i, p)
    while (n-- > 0) { p++; while (items[i] && p >= items[i].parts.length) { i++; p = 0; } }
    return items[i] ? [i, p] : null;
  }
  function prefetch() {
    for (var n = 1; n <= 3; n++) { var q = nextPos(idx, part, n); if (q) synthAt(q[0], q[1]).catch(function () {}); }
    Object.keys(cache).forEach(function (k) {         // free sentences already read
      var a = k.split(":").map(Number);
      if (a[0] < idx - 1) { cache[k].then(function (u) { URL.revokeObjectURL(u); }, function () {}); delete cache[k]; }
    });
  }
  // Dr. Rivero (Nov 27 2026, Android): when the voice fails silently, skipping sentence after sentence races through the
  // text and only the figure pauses take time (a silent "slideshow"). Three failed sentences in a row stop the player.
  var fails = 0;
  function failed() {
    if (++fails < 3) return false;
    fails = 0; stop(true); status("The voice stopped. Tap play to try again.");
    return true;
  }
  // Dr. Rivero (Nov 27 2026, iPad): the reader stopped mid-module. A failed or stalled sentence now gets one retry on a
  // fresh voice engine (the model is cached, so a restart takes seconds), then is read once with the device voice, and
  // the natural voice carries on. Only repeated failures after all that stop the player.
  var retried = {};
  function timed(p, ms) { return new Promise(function (ok, fail) { var t = setTimeout(function () { fail(new Error("timeout")); }, ms); p.then(function (v) { clearTimeout(t); ok(v); }, function (e) { clearTimeout(t); fail(e); }); }); }
  function reviveEngine() {
    var key = natural; if (!key) return Promise.reject(new Error("no voice"));
    if (worker) { try { worker.terminate(); } catch (e) {} }
    worker = null; workerReady = null; workerKey = null;
    return startEngine(key);
  }
  function speakDeviceOnce(my) {                   // one sentence with the built-in voice, then back to the natural voice
    var txt = items[idx] && items[idx].parts[part];
    if (!txt) { part++; speakNext(); return; }
    var t0 = Date.now();
    ES.speak({ text: sayDevice(txt), voice: voice || undefined, rate: rate, pitch: 1, volume: 1, force: true,
      end: function () { if (my !== token) return; if (txt.length > 30 && Date.now() - t0 < 150) { if (failed()) return; } else fails = 0; part++; speakNext(); },
      error: function (e) { if (my !== token) return; if (e && /interrupted|canceled/.test(e.error || "")) return; if (failed()) return; part++; speakNext(); }
    }).catch(function () { if (my !== token) return; if (failed()) return; part++; speakNext(); });
  }
  function speakNatural(my) {
    var it = items[idx];
    status("Reading aloud");
    var key = idx + ":" + part;
    timed(synthAt(idx, part), 20000).then(function (url) {
      if (my !== token || !playing) return;
      delete retried[key];
      var a = audioEl();
      a.src = url; audKey = key; a.playbackRate = rate;
      a.play().then(function () { mediaState(); }).catch(function () { stop(true); status("Tap play to continue."); });
      prefetch();
    }, function () {
      if (my !== token || !playing) return;
      delete cache[key];
      if (!retried[key]) {                          // first failure: restart the voice engine and try the same sentence again
        retried[key] = 1;
        status("Reconnecting the natural voice…");
        reviveEngine().then(function () { if (my === token && playing) speakNatural(my); },
                            function () { if (my === token && playing) speakDeviceOnce(my); });
        return;
      }
      delete retried[key];
      speakDeviceOnce(my);                          // still failing: read this sentence with the device voice
    });
    if (!cache[nextPos(idx, part, 1) ? nextPos(idx, part, 1).join(":") : ""]) prefetch();
  }
  function useDevice(msg) {
    natural = null; ls(K_VOICE, voice ? voice.voiceURI : null);
    if (voiceSel && voice && !voiceSel.querySelector('option[value="' + CSS.escape(voice.voiceURI) + '"]')) {
      var o = document.createElement("option"); o.value = voice.voiceURI; o.textContent = "Built-in voice";
      voiceSel.appendChild(o);
    }
    if (voiceSel) voiceSel.value = voice ? voice.voiceURI : "";
    if (msg) status(msg);
  }
  function mediaState() {
    if (!("mediaSession" in navigator)) return;
    try {
      var h1 = document.querySelector(".hero h1, h1");
      navigator.mediaSession.metadata = new MediaMetadata({ title: h1 ? cleanText(h1) : document.title, artist: GUIDE ? "Renal Care Matters" : "Renal Care Academy",
        album: secEl ? secEl.textContent : "" });
      navigator.mediaSession.playbackState = playing ? "playing" : "paused";
    } catch (e) {}
  }
  if ("mediaSession" in navigator) {
    try {
      navigator.mediaSession.setActionHandler("play", function () { if (!playing) play(); });
      navigator.mediaSession.setActionHandler("pause", function () { if (playing) stop(true); });
      navigator.mediaSession.setActionHandler("previoustrack", function () { jumpSection(-1); });
      navigator.mediaSession.setActionHandler("nexttrack", function () { jumpSection(1); });
    } catch (e) {}
  }
  /* ---------- figures (Dr. Rivero, Nov 28 2026): open the image first, read its description while it is on screen,
     close it when the description ends (never under 14 s on screen; a longer description keeps it up, plus a short tail), then read on ---------- */
  var FIG_MIN = 14000, FIG_TAIL = 1200, figTimer = 0, figOpen = false, figAt = 0;
  function closeFig() {
    clearTimeout(figTimer); figTimer = 0;
    if (!figOpen) return; figOpen = false;
    var lb = document.getElementById("img-lb");
    if (lb && lb.classList.contains("open")) { lb.classList.remove("open"); document.body.style.overflow = ""; }
  }
  function wantFig(it) { return !!(it && it.fig) && !document.hidden && (slides || figsOn()); }   // screen off: no one can see it
  function openFigure(img, my) {
    status("Showing the figure");
    try { img.scrollIntoView({ block: "center", behavior: "smooth" }); } catch (e) {}
    setTimeout(function () {                                         // the image lightbox opens on a tap
      if (my !== token || !playing) return;
      figOpen = true; figAt = Date.now(); img.click();
      setTimeout(function () { if (my === token && playing) { status("Reading aloud"); speakNext(); } }, 700);   // let it zoom, then read
    }, 400);
  }
  function cancelAll() {
    closeFig();
    try { ES.cancel(); } catch (e) {}
    cancelAnimationFrame(raf);
    if (aud && aud.src !== SILENT) { try { aud.pause(); } catch (e) {} }
  }
  function restart() { token++; cancelAll(); audKey = null; setTimeout(speakNext, 60); }

  function speakNext() {
    var my = ++token;
    if (!playing) return;
    var it = items[idx];
    if (!it) { finish(); return; }
    if (part >= it.parts.length) {
      if (figOpen) {                                                 // description finished: keep the image a moment, then close
        var wait = Math.max(FIG_TAIL, FIG_MIN - (Date.now() - figAt));
        figTimer = setTimeout(function () { closeFig(); if (my !== token || !playing) return; idx++; part = 0; save(); speakNext(); }, wait);
        return;
      }
      idx++; part = 0; save(); speakNext(); return;
    }
    if (wantFig(it) && !figOpen) { if (part === 0) mark(); openFigure(it.fig, my); return; }
    if (part === 0) mark();
    hlSentence();
    if (natural) { speakNatural(my); return; }
    var t0 = Date.now(), txt = it.parts[part];
    ES.speak({ text: sayDevice(txt), voice: voice || undefined, rate: rate, pitch: 1, volume: 1, force: true,
      end: function () {
        if (my !== token) return;
        if (txt.length > 30 && Date.now() - t0 < 150) { if (failed()) return; }   // "ended" at once: nothing was spoken
        else fails = 0;
        part++; speakNext();
      },
      error: function (e) { if (my !== token) return; if (e && /interrupted|canceled/.test(e.error || "")) return; if (failed()) return; part++; speakNext(); }
    }).catch(function () {});
  }
  var askedDl = false;
  var DL_MSG = "The natural voice is a free, one-time download of about 90 MB. After that it also works without a signal. Use Wi-Fi if you can.\n\nDownload it now?\n(Cancel uses your device's built-in voice for now.)";
  function play() {
    fails = 0;
    if (natural) unlockAudio();
    if (items.length && items[idx]) { lastUserScroll = 0; mark(true); hlSentence(); }   // show the place at once, before the voice is ready
    init().then(function () {
      if (!items.length) build();
      if (natural && aud && audKey === idx + ":" + part && aud.src !== SILENT && aud.currentTime > 0 && !aud.ended) {
        playing = true; setUI(); keepAwake(true);                  // natural voice resumes mid-sentence
        aud.playbackRate = rate;
        aud.play().then(function () { mediaState(); }).catch(function () {});
        return;
      }
      if (natural && !ls(K_NATURAL_OK) && !askedDl) {
        askedDl = true;
        if (!window.confirm(DL_MSG)) { ls(K_NO_DL, "1"); useDevice("Using your device's built-in voice. Pick Lessac or Ryan in the voice menu any time to download it."); }
        else ls(K_NO_DL, null);
      }
      playing = true; setUI(); keepAwake(true);
      if (natural) {
        status(ls(K_NATURAL_OK) ? "Loading the natural voice…" : "Downloading natural voice…");
        startEngine(natural).then(function () { if (playing) speakNext(); }, function () {
          useDevice("The natural voice could not load here, so your device's voice is reading.");
          if (playing) speakNext();
        });
      } else speakNext();
    });
  }
  function stop(keep) {
    playing = false; token++;
    // Auto-scrolling speech may have triggered the site's independent scroll-down hiding.
    // Restore that state too when the reader pauses or closes on a phone.
    if (ui && !ui.hidden && matchMedia("(max-width:640px)").matches) document.documentElement.classList.remove("rcm-fw-hide");
    closeFig();
    try { ES.cancel(); } catch (e) {}
    cancelAnimationFrame(raf);
    if (aud && aud.src !== SILENT) { try { aud.pause(); } catch (e) {} }        // natural voice keeps its place
    keepAwake(false); setUI(); mediaState(); if (keep) save();
  }
  function finish() {
    stop(false); idx = 0; part = 0;
    if (slides) { mark(); status("Slideshow finished. Tap play to watch again."); return; }
    ls(posKey(), null); mark(); status("Finished. Tap play to listen again.");
  }
  function jumpSection(d) {
    if (slides) {
      idx = Math.max(0, Math.min(items.length - 1, idx + d)); part = 0; audKey = null;
      if (playing) restart(); else mark(true);
      return;
    }
    var cur = items[idx] ? items[idx].sec : -1, target = Math.max(-1, Math.min(sections.length - 1, cur + d));
    if (d < 0 && items[idx] && sections[cur] && idx > sections[cur].first + 1) target = cur;   // back = start of this section first
    idx = target < 0 ? 0 : sections[target].first; part = 0; save();
    audKey = null;
    if (playing) restart(); else mark();
  }
  function keepAwake(on) {
    if (!("wakeLock" in navigator)) return;
    if (on && !wake) navigator.wakeLock.request("screen").then(function (w) { wake = w; w.addEventListener("release", function () { wake = null; }); }).catch(function () {});
    if (!on && wake) { wake.release().catch(function () {}); wake = null; }
  }
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "visible" && playing) keepAwake(true);
  });
  window.addEventListener("pagehide", function () { if (playing) stop(true); });

  /* ---------- UI ---------- */
  var IC = {
    play: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>',
    pause: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" fill="currentColor"/></svg>',
    prev: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2v14H6zM19 5.5v13L9 12z" fill="currentColor"/></svg>',
    next: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16 5h2v14h-2zM5 5.5v13L15 12z" fill="currentColor"/></svg>',
    close: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>',
    fig: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="14" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="9" cy="10" r="1.8" fill="currentColor"/><path d="M5 17l4.5-4.5 3 3 2.5-2.5L19 17" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',
    figOff: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="14" rx="2" fill="none" stroke="currentColor" stroke-width="2" opacity=".55"/><path d="M4 4l16 16" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>',
    head: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 14v-2a8 8 0 0 1 16 0v2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><rect x="3" y="13" width="4.5" height="7" rx="1.6" fill="currentColor"/><rect x="16.5" y="13" width="4.5" height="7" rx="1.6" fill="currentColor"/></svg>'
  };
  function status(t) { if (statusEl) statusEl.textContent = t; }
  function setUI() {
    if (!playBtn) return;
    playBtn.innerHTML = playing ? IC.pause : IC.play;
    playBtn.setAttribute("aria-label", playing ? "Pause" : "Play"); playBtn.setAttribute("data-tip", playing ? "Pause" : "Play");
    playBtn.setAttribute("aria-pressed", playing ? "true" : "false");
    status(playing ? "Reading aloud" : "Paused");
    document.body.classList.toggle("rcm-tts-playing", playing);
  }
  function figsOn() { return ls(K_FIGS) !== "0"; }
  function setFigBtn() {
    if (!figBtn) return; var on = figsOn();
    figBtn.innerHTML = on ? IC.fig : IC.figOff;
    figBtn.setAttribute("aria-pressed", on ? "true" : "false");
    figBtn.setAttribute("aria-label", on ? "Pause to show figures: on" : "Pause to show figures: off");
    figBtn.setAttribute("data-tip", on ? "Figures: show each while its description is read" : "Figures: not shown");
  }
  function rateLabel() { return (rate === 1 ? "1" : String(rate)) + "×"; }

  // Delegate shortcuts to the page's own controls; no second bookmark, language, or theme state.
  var moreBtn, moreMenu;
  function closeMore(refocus) {
    if (!moreMenu || moreMenu.hidden) return;
    moreMenu.hidden = true;
    moreBtn.setAttribute("aria-expanded", "false");
    if (refocus) moreBtn.focus({ preventScroll: true });
  }
  function bookmarkButton() {
    var it = items[idx], sec = it && it.el && it.el.closest("section[id]");
    return sec && sec.querySelector(".rcn-rib") || null;
  }
  function openMore(last) {
    moreMenu.textContent = "";
    function item(label, action) {
      var b = document.createElement("button");
      b.type = "button"; b.setAttribute("role", "menuitem"); b.tabIndex = -1;
      b.textContent = label;
      b.addEventListener("click", function () { closeMore(true); action(); });
      moreMenu.appendChild(b);
    }
    var bm = bookmarkButton();
    if (bm) item(bm.getAttribute("aria-pressed") === "true" ? "Remove bookmark from this section" : "Bookmark this section", function () { bm.click(); });
    var focus = document.querySelector(document.documentElement.classList.contains("rcf-on") ? ".rcf-x" : ".rcf-fab");
    if (focus) item(document.documentElement.classList.contains("rcf-on") ? "Exit focus mode" : "Focus mode", function () { focus.click(); });
    var langs = [["en", "EN"], ["tl", "TL"], ["ceb", "CEB"], ["kap", "KAP"]];
    if (GUIDE && langs.every(function (l) { return document.getElementById("glb-" + l[0]); })) {
      langs.forEach(function (l) {
        var chip = document.getElementById("glb-" + l[0]);
        item("Language: " + l[1] + (chip.classList.contains("active") ? " (selected)" : ""), function () {
          // Close before the chip runs so body-class observers settle before the page changes language.
          if (l[0] !== "en") closePlayer();
          Promise.resolve().then(function () { chip.click(); });
        });
      });
    }
    var theme = document.querySelector('#darkToggle,#darkToggleF,#darkToggle2,#floatDarkBtn,#dark-toggle,[onclick*="toggleDark"]');
    if (theme) item("Appearance", function () {
      if (window.rcTheme && typeof window.rcTheme.open === "function") {
        if (playing) stop(true);
        setTimeout(function () { window.rcTheme.open(moreBtn); }, 0);
      }
      else theme.click();
    });
    var top = document.querySelector(".scroll-top-btn");
    if (top) item("Back to top", function () { top.click(); });
    moreMenu.hidden = false;
    moreBtn.setAttribute("aria-expanded", "true");
    var buttons = moreMenu.querySelectorAll("button");
    if (buttons.length) buttons[last ? buttons.length - 1 : 0].focus({ preventScroll: true });
  }

  function openPlayer() {
    if (!ui) {
      ui = document.createElement("div");
      ui.className = "rcm-tts-ui rcm-tts-bar no-print";
      if (window.ResizeObserver) new ResizeObserver(syncBarHeight).observe(ui);
      ui.setAttribute("role", "region");
      ui.setAttribute("aria-label", "Listen to this " + WORD);
      ui.innerHTML =
        '<div class="rcm-tts-info"><span class="rcm-tts-status" aria-live="polite">Paused</span><span class="rcm-tts-sec"></span></div>' +
        '<div class="rcm-tts-ctrls">' +
          '<button type="button" class="rcm-tts-b" data-a="prev" data-tip="Previous section" aria-label="Previous section">' + IC.prev + '</button>' +
          '<button type="button" class="rcm-tts-b rcm-tts-play" data-a="play" data-tip="Play" aria-label="Play" aria-pressed="false">' + IC.play + '</button>' +
          '<button type="button" class="rcm-tts-b" data-a="next" data-tip="Next section" aria-label="Next section">' + IC.next + '</button>' +
          '<button type="button" class="rcm-tts-b rcm-tts-rate" data-a="rate" data-tip="Reading speed" aria-label="Reading speed">' + rateLabel() + '</button>' +
          '<button type="button" class="rcm-tts-b rcm-tts-fig" data-a="figs"></button>' +
          '<label class="rcm-tts-vl" data-tip="Voice"><span class="rcm-tts-sr">Voice</span><select class="rcm-tts-voice" aria-label="Voice"></select></label>' +
          '<button type="button" class="rcm-tts-b rcm-tts-more" data-a="more" data-tip="More" aria-label="More" aria-haspopup="menu" aria-expanded="false" aria-controls="rcm-tts-more-menu">⋯</button>' +
          '<button type="button" class="rcm-tts-b rcm-tts-x" data-a="close" data-tip="Stop and close" aria-label="Stop and close the player">' + IC.close + '</button>' +
        '</div><div class="rcm-tts-menu" id="rcm-tts-more-menu" role="menu" aria-label="More reading options" hidden></div>';
      document.body.appendChild(ui);
      moreBtn = ui.querySelector('.rcm-tts-more'); moreMenu = ui.querySelector('.rcm-tts-menu');
      window.addEventListener('resize', function () { if (!matchMedia('(max-width:640px)').matches) closeMore(false); });
      document.addEventListener('pointerdown', function (e) { if (!moreMenu.contains(e.target) && !moreBtn.contains(e.target)) closeMore(false); });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && !moreMenu.hidden) { e.preventDefault(); e.stopImmediatePropagation(); closeMore(true); }
      }, true);
      ui.addEventListener('keydown', function (e) {
        if (e.target === moreBtn && /^(ArrowDown|ArrowUp)$/.test(e.key)) { e.preventDefault(); openMore(e.key === 'ArrowUp'); return; }
        if (moreMenu.hidden) return;
        if (e.key === 'Tab') { closeMore(true); return; }
        var buttons = Array.prototype.slice.call(moreMenu.querySelectorAll('button')), at = buttons.indexOf(document.activeElement);
        if (at < 0) return;
        if (/^(ArrowDown|ArrowUp|Home|End)$/.test(e.key)) {
          e.preventDefault();
          var next = e.key === 'Home' ? 0 : e.key === 'End' ? buttons.length - 1 : (at + (e.key === 'ArrowDown' ? 1 : -1) + buttons.length) % buttons.length;
          buttons[next].focus({ preventScroll: true });
        }
      });
      statusEl = ui.querySelector(".rcm-tts-status"); secEl = ui.querySelector(".rcm-tts-sec");
      playBtn = ui.querySelector(".rcm-tts-play"); rateBtn = ui.querySelector(".rcm-tts-rate"); voiceSel = ui.querySelector(".rcm-tts-voice");
      figBtn = ui.querySelector(".rcm-tts-fig"); setFigBtn();
      ui.addEventListener("pointerdown", function (e) {               // touch screens have no hover: show the tip for a moment
        if (e.pointerType === "mouse") return;
        var t = e.target.closest("[data-tip]"); if (!t) return;
        ui.querySelectorAll(".rcm-tip-on").forEach(function (n) { n.classList.remove("rcm-tip-on"); });
        t.classList.add("rcm-tip-on"); clearTimeout(t._tip); t._tip = setTimeout(function () { t.classList.remove("rcm-tip-on"); }, 1600);
      });
      ui.addEventListener("click", function (e) {
        var b = e.target.closest("button[data-a]"); if (!b) return;
        var a = b.getAttribute("data-a");
        if (a === "more") { if (moreMenu.hidden) openMore(false); else closeMore(false); }
        else if (a === "play") { if (playing) stop(true); else play(); }
        else if (a === "prev") jumpSection(-1);
        else if (a === "next") jumpSection(1);
        else if (a === "figs") {
          var on = !figsOn(); ls(K_FIGS, on ? null : "0"); setFigBtn();
          if (!on && figOpen) { var tail = !!figTimer; closeFig(); if (tail) { idx++; part = 0; save(); restart(); } }   // turned off mid-figure: read on
        }
        else if (a === "rate") {
          rate = RATES[(RATES.indexOf(rate) + 1) % RATES.length] || 1; ls(K_RATE, String(rate)); rateBtn.textContent = rateLabel();
          rateBtn.setAttribute("aria-label", "Reading speed " + rateLabel());
          if (natural) { if (aud) aud.playbackRate = rate; }
          else if (playing) restart();
        } else if (a === "close") closePlayer();
      });
      voiceSel.addEventListener("change", function () {
        var val = voiceSel.value, was = playing;
        if (val.indexOf("piper:") === 0) {
          var key = val.slice(6);
          if (!ls(K_NATURAL_OK) && !window.confirm(DL_MSG.replace(/\n\(Cancel.*$/, ""))) {
            voiceSel.value = natural ? "piper:" + natural : (voice ? voice.voiceURI : ""); return;
          }
          if (was) stop(true);
          natural = key; askedDl = true; ls(K_NO_DL, null); ls(K_VOICE, val); unlockAudio();
          status("Downloading natural voice…");
          startEngine(key).then(function () { status(was ? "Reading aloud" : "Natural voice ready. Tap play."); if (was) play(); },
            function () { useDevice("The natural voice could not download. Check the connection and try again."); });
          return;
        }
        var vs = []; try { vs = ES.voices() || []; } catch (x) {}
        voice = vs.filter(function (v) { return v.voiceURI === val; })[0] || voice;
        var fromNatural = !!natural; natural = null;
        if (voice) ls(K_VOICE, voice.voiceURI);
        if (fromNatural && aud) { try { aud.pause(); } catch (x) {} audKey = null; }
        if (playing) restart();
      });
      init().then(function (vs) {
        var g1 = document.createElement("optgroup"), g2 = document.createElement("optgroup");
        g1.label = ls(K_NATURAL_OK) ? "Natural voices (downloaded)" : "Natural voices (free, one-time download)";
        g2.label = "This device's voice";
        if (canNatural()) {
          NATURAL.forEach(function (n) {
            var o = document.createElement("option"); o.value = "piper:" + n.key; o.textContent = n.label;
            if (natural === n.key) o.selected = true;
            g1.appendChild(o);
          });
          voiceSel.appendChild(g1);
        }
        if (!g1.children.length || !natural) (vs || []).forEach(function (v) {
          var o = document.createElement("option"); o.value = v.voiceURI;
          o.textContent = g1.children.length ? "Built-in voice" : voiceLabel(v);
          if (!natural && voice && v.voiceURI === voice.voiceURI) o.selected = true;
          g2.appendChild(o);
        });
        if (g2.children.length) voiceSel.appendChild(g2);
        if ((!vs || !vs.length) && !g1.children.length) { status("This device has no English voice installed."); voiceSel.disabled = true; }
      });
    }
    ui.hidden = false;
    syncBarHeight();
    ui.classList.toggle("rcm-slides", slides);
    ui.querySelector('[data-a="prev"]').setAttribute("data-tip", slides ? "Previous figure" : "Previous section");
    ui.querySelector('[data-a="next"]').setAttribute("data-tip", slides ? "Next figure" : "Next section");
    document.body.classList.add("rcm-tts-on");
    build();
    playBtn.focus({ preventScroll: true });
  }
  function closePlayer() {
    closeMore(false);
    stop(true); audKey = null;
    document.querySelectorAll(".rcm-tts-cur").forEach(function (n) { n.classList.remove("rcm-tts-cur"); });
    hl("rcm-tts-sent", null);
    if (ui) ui.hidden = true;
    document.body.classList.remove("rcm-tts-on");
    if (launch) launch.focus({ preventScroll: true });
  }

  /* ---------- launch button (in the hero, under the title) ---------- */
  var launch = null, launchRow = null;
  function addLaunch() {
    var anchor = document.querySelector(".hero .hero-meta") || document.querySelector(".hero h1");
    if (!anchor) return;
    var saved = null; try { saved = JSON.parse(ls(posKey()) || "null"); } catch (e) {}
    launch = document.createElement("button");
    launch.type = "button";
    launch.className = "rcm-tts-ui rcm-tts-launch no-print";
    launch.innerHTML = IC.head + '<span>' + (saved && saved.i > 0 ? "Resume listening" : "Listen to this " + WORD) + '</span>';
    launch.setAttribute("aria-label", (saved && saved.i > 0 ? "Resume listening to" : "Listen to") + " this " + WORD + ", read aloud by your device");
    launch.addEventListener("click", function () {
      if (slides) { stop(true); slides = false; }
      openPlayer();
      if (saved && saved.i > 0 && saved.i < items.length) { idx = saved.i; part = 0; } else { idx = 0; part = 0; }
      saved = null;
      play();
    });
    var row = document.createElement("div");
    row.className = "rcm-tts-row no-print";
    launchRow = row;
    row.appendChild(launch);
    anchor.parentNode.insertBefore(row, anchor.nextSibling);
    if (saved && saved.i > 0) {                                     // a saved place: also offer a fresh start
      var again = document.createElement("button");
      again.type = "button";
      again.className = "rcm-tts-ui rcm-tts-again no-print";
      again.innerHTML = IC.prev + '<span>Start from the beginning</span>';
      again.setAttribute("aria-label", "Listen to this " + WORD + " from the beginning");
      again.addEventListener("click", function () {
        saved = null; try { localStorage.removeItem(posKey()); } catch (e) {}
        if (slides) { stop(true); slides = false; }
        openPlayer(); idx = 0; part = 0; play();
        again.remove();
        launch.querySelector("span").textContent = "Listen to this " + WORD;
      });
      row.appendChild(again);
    }
    var nfig = [].filter.call(document.querySelectorAll("main section.section figure"), function (f) {
      return f.querySelector("img") && f.querySelector("figcaption") && visible(f); }).length;
    if (nfig) {                                                      // Figure slideshow: each picture shown while its description is read
      var show = document.createElement("button");
      show.type = "button";
      show.className = "rcm-tts-ui rcm-tts-again rcm-tts-show no-print";
      show.innerHTML = IC.fig + '<span>Figure slideshow (' + nfig + ')</span>';
      show.setAttribute("aria-label", "Figure slideshow: show each of the " + nfig + " figures while its description is read");
      show.addEventListener("click", function () {
        if (!slides) stop(true);
        slides = true; openPlayer(); idx = 0; part = 0; play();
      });
      row.appendChild(show);
    }
  }

  // Real floating controls shared by guides, Academy, and the app drawers (site-nav's widget list).
  var FLOATS = ":is(.float-controls,.float-controls-left,.print-btn,.dl-fab,.scroll-top-btn,.sc-fab,.rcm-lf,.rcf-fab,.rcn-fab,.sch-tab,.pa-tab,.ca-tab,.dd-app-tab,.at-tab,.erd-tab,.rcm-srch-fab,.ckd-widget,.atl-theme,.atl-pill,.calc-nav-pill)";
  var css = document.createElement("style");
  css.id = "rcm-tts-css";
  css.textContent = [
    ".rcm-tts-row{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:12px 0 4px}.rcm-tts-launch{display:inline-flex;align-items:center;gap:7px;margin:0;padding:7px 14px 7px 11px;min-height:38px;border-radius:999px;border:2px solid #1F3864;background:#1F3864;color:#fff;font:700 14px/1.1 Inter,Manrope,system-ui,sans-serif;cursor:pointer;box-shadow:0 6px 16px -8px rgba(20,40,75,.55)}",
    ".rcm-tts-launch svg{width:17px;height:17px}.rcm-tts-launch:hover{background:#16294a}",
    ".rcm-tts-again{display:inline-flex;align-items:center;gap:6px;margin:0;padding:6px 13px 6px 10px;min-height:38px;border-radius:999px;border:2px solid #1F3864;background:transparent;color:#1F3864;font:700 13.5px/1.1 Inter,Manrope,system-ui,sans-serif;cursor:pointer}",
    ".rcm-tts-again svg{width:15px;height:15px}.rcm-tts-again:hover{background:rgba(31,56,100,.08)}.rcm-tts-again:focus-visible{outline:3px solid #f0a81e;outline-offset:2px}",
    "html[data-theme='dark'] .rcm-tts-again{border-color:#f0a81e;color:#f3c46a}",
    ".rcm-tts-launch:focus-visible,.rcm-tts-b:focus-visible,.rcm-tts-voice:focus-visible{outline:3px solid #f0a81e;outline-offset:2px}",
    ".rcm-tts-bar{position:fixed;z-index:100002;left:50%;bottom:16px;transform:translateX(-50%);width:fit-content;max-width:calc(100% - 150px);background:#13233f;color:#fff;border-radius:14px;padding:6px 8px;box-shadow:0 14px 40px -10px rgba(0,0,0,.55);border:1px solid rgba(255,255,255,.14);font-family:Inter,Manrope,system-ui,sans-serif}",
    ".rcm-tts-bar[hidden]{display:none}",
    ".rcm-tts-info{display:flex;gap:8px;align-items:baseline;width:0;min-width:100%;padding:0 2px 5px}",
    ".rcm-tts-status{font:800 10.5px/1 Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#f3c46a;flex:none}",
    ".rcm-tts-sec{font-size:12.5px;color:#e6edf8;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}",
    ".rcm-tts-ctrls{display:flex;align-items:center;gap:6px}",
    ".rcm-tts-b{flex:none;display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:10px;border:1px solid rgba(255,255,255,.22);background:rgba(255,255,255,.08);color:#fff;cursor:pointer;font:800 13px/1 Inter,sans-serif}",
    ".rcm-tts-b svg{width:20px;height:20px}.rcm-tts-b:hover{background:rgba(255,255,255,.16)}",
    ".rcm-tts-play{width:46px;height:46px;border-radius:50%;background:#f0a81e;border-color:#f0a81e;color:#13233f}.rcm-tts-play:hover{background:#ffc04a}",
    ".rcm-tts-play svg{width:24px;height:24px}",
    ".rcm-tts-x{margin-left:auto}.rcm-tts-more{display:none}",
    ".rcm-tts-menu{position:absolute;right:6px;bottom:calc(100% + 8px);max-height:calc(100dvh - 120px);overflow-y:auto;width:240px;max-width:calc(100vw - 24px);padding:5px;border:1px solid rgba(255,255,255,.3);border-radius:12px;background:#13233f;box-shadow:0 10px 28px rgba(0,0,0,.3);color:#fff}",
    ".rcm-tts-menu[hidden]{display:none}.rcm-tts-menu button{display:block;width:100%;min-height:40px;padding:9px 12px;text-align:left;border:0;border-radius:8px;background:transparent;color:inherit;font:600 13px/1.3 Inter,system-ui,sans-serif;cursor:pointer}",
    ".rcm-tts-menu button:hover,.rcm-tts-menu button:focus-visible{background:#29446e;outline:2px solid #f0a81e;outline-offset:-2px}",
    ".rcm-slides .rcm-tts-fig{display:none}",
    "[data-tip]{position:relative}",
    ".rcm-tts-bar [data-tip]::after{content:attr(data-tip);position:absolute;bottom:calc(100% + 8px);left:50%;transform:translateX(-50%);white-space:nowrap;background:#0b1527;color:#fff;font:600 12px/1.2 Inter,sans-serif;padding:6px 9px;border-radius:7px;box-shadow:0 6px 16px rgba(0,0,0,.35);opacity:0;pointer-events:none;transition:opacity .12s;z-index:2}",
    ".rcm-tts-ctrls>[data-tip]:first-child::after{left:0;transform:none}.rcm-tts-ctrls>[data-tip]:last-child::after{left:auto;right:0;transform:none}",
    "@media (hover:hover){.rcm-tts-bar [data-tip]:hover::after{opacity:1}}",
    ".rcm-tts-bar [data-tip]:focus-visible::after,.rcm-tts-bar .rcm-tip-on::after{opacity:1}",
    ".rcm-tts-fig[aria-pressed='true']{border-color:#f0a81e;color:#f3c46a}",
    ".rcm-tts-vl{flex:none;width:150px;min-width:0;position:relative}.rcm-tts-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}",
    ".rcm-tts-voice{width:100%;min-width:0;height:40px;border-radius:10px;border:1px solid rgba(255,255,255,.22);background:#1d3157;color:#fff;font:600 13px Inter,sans-serif;padding:0 6px}",
    ".rcm-tts-cur{background:#fff8dc !important;box-shadow:0 0 0 6px #fff8dc;border-radius:4px;color:#1e2a38 !important}",
    "::highlight(rcm-tts-sent){background-color:#ffe38f;color:#1e2a38}",
    "html[data-theme='dark'] .rcm-tts-cur{background:#2b2717 !important;box-shadow:0 0 0 6px #2b2717;color:#fff6dc !important}",
    "html[data-theme='dark'] ::highlight(rcm-tts-sent){background-color:#6b5414;color:#fff}",
    "html[data-theme='dark'] .rcm-tts-launch{background:#f0a81e;border-color:#f0a81e;color:#13233f}",
    "body.rcm-tts-on{padding-bottom:96px}",
    "body.rcm-tts-on .rcn-toast,body.rcm-tts-on .rcn-resume{display:none !important}",
    "@media (max-width:640px){.rcm-tts-bar{width:calc(100% - 12px);max-width:none;bottom:6px;padding:5px 6px}",
    "  .rcm-tts-more{display:inline-flex}.rcm-tts-ctrls{gap:4px;flex-wrap:nowrap}.rcm-tts-b{width:38px;height:38px}.rcm-tts-play{width:44px;height:44px}",
    "  .rcm-tts-vl{flex:1 1 0;width:auto}.rcm-tts-voice{height:38px;font-size:12px;padding:0 4px}",
    "  body.rcm-tts-on{padding-bottom:92px}",
    "}",
    "@media (max-width:640px){" + FLOATS + "{transition:opacity .2s,visibility .2s!important}body.rcm-tts-on.rcm-tts-playing " + FLOATS + "{opacity:0!important;visibility:hidden!important;pointer-events:none!important}body.rcm-tts-on.rcm-tts-playing " + FLOATS + " *{visibility:inherit!important;pointer-events:inherit!important}",
    "body.rcm-tts-on:not(.rcm-tts-playing) .rcm-fw:not(.scroll-top-btn){opacity:1!important;pointer-events:auto!important}",
    "html[data-shade='epaper'] " + FLOATS + "{transition:none!important}}",
    "@media (max-width:640px) and (prefers-reduced-motion:reduce){" + FLOATS + "{transition:none!important}}",
    "@media (max-width:360px){.rcm-tts-ctrls{gap:2px}.rcm-tts-b{width:34px;height:38px}.rcm-tts-play{width:40px;height:44px}}",
    "@media print{.rcm-tts-ui{display:none !important}.rcm-tts-cur{background:none !important;box-shadow:none !important}}"
  ].join("\n");
  document.head.appendChild(css);

  /* Guides: the voices read English, so the buttons show only while English is selected; switching the language or the
     Patients / Clinicians view closes the player, and the buttons are rebuilt for the new view (its own saved place). */
  function langOK() {
    var en = document.querySelector("main [data-lang='en']");
    return !en || !en.classList.contains("lang-hidden");
  }
  function guideSync(rebuild) {
    if (ui && !ui.hidden && (rebuild || !langOK())) closePlayer();
    if (rebuild) { if (launchRow) launchRow.remove(); launchRow = null; launch = null; addLaunch(); }
    if (launchRow) launchRow.hidden = !langOK();
  }
  if (GUIDE) {
    document.addEventListener("click", function (e) {
      var t = e.target.closest && e.target.closest("[id^='glb-'], .lang-btn, .audience-tabs button, .audience-tabs a, .mode-toggle button, .guide-toggle-bar button");
      if (!t) return;
      var modeSwitch = !/^glb-/.test(t.id || "") && !t.classList.contains("lang-btn");
      setTimeout(function () { guideSync(modeSwitch); }, 80);
    });
  }
  function start() { addLaunch(); if (GUIDE) guideSync(false); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
