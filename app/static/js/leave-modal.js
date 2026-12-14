/* Vlastný potvrdzovací modal v štýle appky (namiesto natívneho confirm).
   Vráti Promise<boolean> — true = ukončiť test, false = zostať. Text aj tlačidlá
   prídu v `lbl` (leaveTitle, leaveWarn, leaveStay, leaveConfirm). */
function confirmLeave(lbl) {
    return new Promise(resolve => {
        const modal = document.getElementById('leaveModal');
        const stayBtn = document.getElementById('leaveStayBtn');
        const confirmBtn = document.getElementById('leaveConfirmBtn');

        document.getElementById('leaveTitle').textContent = lbl.leaveTitle;
        document.getElementById('leaveText').textContent  = lbl.leaveWarn;
        stayBtn.textContent    = lbl.leaveStay;
        confirmBtn.textContent = lbl.leaveConfirm;
        modal.classList.add('show');

        function cleanup(result) {
            modal.classList.remove('show');
            stayBtn.removeEventListener('click', onStay);
            confirmBtn.removeEventListener('click', onLeave);
            modal.removeEventListener('click', onBackdrop);
            document.removeEventListener('keydown', onKey);
            resolve(result);
        }
        const onStay = () => cleanup(false);
        const onLeave = () => cleanup(true);
        const onBackdrop = e => { if (e.target === modal) cleanup(false); };
        const onKey = e => { if (e.key === 'Escape') cleanup(false); };

        stayBtn.addEventListener('click', onStay);
        confirmBtn.addEventListener('click', onLeave);
        modal.addEventListener('click', onBackdrop);
        document.addEventListener('keydown', onKey);
    });
}

function isLeaveModalOpen() {
    return document.getElementById('leaveModal').classList.contains('show');
}
