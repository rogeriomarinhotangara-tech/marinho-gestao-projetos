{
  const marcar = (b, t) => { b.textContent = t; b.classList.add('ok'); setTimeout(() => { b.textContent = 'Copiar'; b.classList.remove('ok'); }, 1800); };
  const reserva = (txt) => {
    const a = document.createElement('textarea');
    a.value = txt; a.setAttribute('readonly', ''); a.style.position = 'fixed'; a.style.opacity = '0';
    document.body.appendChild(a); a.select(); a.setSelectionRange(0, txt.length);
    let ok = false; try { ok = document.execCommand('copy'); } catch (e) {}
    a.remove(); return ok;
  };
  const selecionar = (el) => { const r = document.createRange(); r.selectNodeContents(el); const s = getSelection(); s.removeAllRanges(); s.addRange(r); };
  document.addEventListener('click', async (ev) => {
    const b = ev.target.closest('.cp'); if (!b) return;
    const el = b.closest('.blk').querySelector('.tx'); const txt = el.textContent;
    try { await navigator.clipboard.writeText(txt); marcar(b, 'Copiado'); }
    catch (e) { if (reserva(txt)) marcar(b, 'Copiado'); else { selecionar(el); b.textContent = 'Texto selecionado'; } }
  });
}
