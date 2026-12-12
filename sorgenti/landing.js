    // =========================================================================
    // 0. PRIMA PAGINA: REGISTRAZIONE / ACCESSO
    // DEMO: l'accesso non è ancora collegato a Google o a un server.
    // Email e password non vengono salvate né inviate.
    // Da collegare: accediConGoogle() e inviaAccessoEmail().
    // =========================================================================
    let modoAccesso = 'registrati'; // 'registrati' | 'accedi'

    function cambiaModoAccesso() {
      modoAccesso = modoAccesso === 'registrati' ? 'accedi' : 'registrati';
      const nuovo = modoAccesso === 'registrati';
      const azione = nuovo ? 'Registrati' : 'Accedi';
      document.getElementById('ap-google-testo').textContent = `${azione} con Google`;
      document.getElementById('ap-email-testo').textContent = `${azione} con l’email`;
      document.getElementById('ap-form-titolo').textContent = `${azione} con l’email`;
      document.getElementById('ap-invia').textContent = azione;
      document.getElementById('ap-cambio-testo').textContent = nuovo ? 'Hai già un account?' : 'Non hai un account?';
      document.getElementById('ap-cambio-btn').textContent = nuovo ? 'Accedi' : 'Registrati';
      document.getElementById('ap-password-label').textContent = nuovo ? 'Password (almeno 8 caratteri)' : 'Password';
      document.getElementById('ap-password').autocomplete = nuovo ? 'new-password' : 'current-password';
    }

    function mostraAccessoEmail(apri) {
      document.getElementById('ap-scelta').classList.toggle('hidden', apri);
      document.getElementById('ap-form').classList.toggle('hidden', !apri);
      erroreCampo('ap-email', '');
      erroreCampo('ap-password', '');
      if (apri) document.getElementById('ap-email').focus();
    }

    function mostraPassword() {
      const campo = document.getElementById('ap-password');
      const visibile = campo.type === 'text';
      campo.type = visibile ? 'password' : 'text';
      document.getElementById('ap-mostra').textContent = visibile ? 'Mostra' : 'Nascondi';
    }

    function erroreCampo(id, testo) {
      document.getElementById(`${id}-errore`).textContent = testo;
      document.getElementById(id).setAttribute('aria-invalid', testo ? 'true' : 'false');
    }

    function accediConGoogle() {
      entraDallaPrimaPagina('Demo: l’accesso con Google va ancora collegato');
    }

    function inviaAccessoEmail(evento) {
      evento.preventDefault();
      const email = document.getElementById('ap-email');
      const password = document.getElementById('ap-password');
      const emailOk = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value.trim());
      const passwordOk = modoAccesso === 'accedi' ? password.value.length > 0 : password.value.length >= 8;
      erroreCampo('ap-email', emailOk ? '' : 'Scrivi un’email completa, per esempio nome@gmail.com');
      erroreCampo('ap-password', passwordOk ? '' : (modoAccesso === 'accedi' ? 'Scrivi la password' : 'Usa almeno 8 caratteri'));
      if (!emailOk) { email.focus(); return; }
      if (!passwordOk) { password.focus(); return; }
      password.value = '';
      entraDallaPrimaPagina('Demo: l’accesso con l’email va ancora collegato');
    }

    // Chi è nuovo passa alla seconda pagina (le tre domande); chi ha già risposto entra nel bosco.
    function entraDallaPrimaPagina(messaggio) {
      if (document.activeElement) document.activeElement.blur();
      document.getElementById('apertura').classList.add('hidden');
      showToast(messaggio, '🔑');
    }

