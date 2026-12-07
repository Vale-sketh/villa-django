(function () {
  var button = document.getElementById('language-toggle');

  function readTranslatedLanguage() {
    var match = document.cookie.match(/(?:^|;\s*)googtrans=([^;]+)/);
    if (!match) {
      return 'es';
    }

    var value = decodeURIComponent(match[1]);
    return value.substring(value.lastIndexOf('/') + 1) === 'en' ? 'en' : 'es';
  }

  function setButtonLanguage(translatedLanguage) {
    var targetLanguage = translatedLanguage === 'en' ? 'es' : 'en';
    button.dataset.target = targetLanguage;
    button.textContent = targetLanguage === 'en' ? 'English' : 'Español';
    button.setAttribute(
      'aria-label',
      targetLanguage === 'en' ? 'Cambiar idioma a inglés' : 'Switch language to Spanish'
    );
  }

  window.googleTranslateElementInit = function () {
    new google.translate.TranslateElement(
      {
        pageLanguage: 'es',
        includedLanguages: 'es,en',
        autoDisplay: false
      },
      'google_translate_element'
    );
  };

  var translatedLanguage = readTranslatedLanguage();
  document.documentElement.lang = translatedLanguage;
  setButtonLanguage(translatedLanguage);

  button.addEventListener('click', function () {
    var targetLanguage = button.dataset.target;
    var startedAt = Date.now();
    button.disabled = true;

    var waitForTranslator = window.setInterval(function () {
      var translator = document.querySelector('#google_translate_element .goog-te-combo');

      if (translator) {
        window.clearInterval(waitForTranslator);
        document.cookie = 'googtrans=/es/' + targetLanguage + '; path=/; SameSite=Lax';
        translator.value = targetLanguage;
        translator.dispatchEvent(new Event('change'));
        document.documentElement.lang = targetLanguage;
        setButtonLanguage(targetLanguage);
        button.disabled = false;
      } else if (Date.now() - startedAt >= 12000) {
        window.clearInterval(waitForTranslator);
        button.disabled = false;
        window.alert('No se pudo cargar la traducción. Revisa tu conexión e inténtalo de nuevo.');
      }
    }, 100);
  });
})();
