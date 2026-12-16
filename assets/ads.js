/* Google Ads: tag da conta e conversão "Contato" (clique no WhatsApp, ligação ou criar conta). */
(function () {
  var AW = 'AW-18639269149';
  var CONVERSAO = AW + '/tkDuCMj7-s0dEJ3a8rdF';
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  gtag('js', new Date());
  gtag('config', AW);
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + AW;
  document.head.appendChild(s);

  var ultimo = 0;
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    var h = a.getAttribute('href') || '';
    var lead = /wa\.me\/|api\.whatsapp\.com|whatsapp:\/\//i.test(h) || /^tel:/i.test(h) || /app\.gruposax\.com\.br\/cadastro/i.test(h) || /asaas\.com\//i.test(h);
    if (!lead) return;
    var agora = Date.now();
    if (agora - ultimo < 3000) return; // um clique, uma conversão
    ultimo = agora;
    try { gtag('event', 'conversion', { send_to: CONVERSAO, value: 1.0, currency: 'BRL' }); } catch (err) {}
  }, true);
})();
