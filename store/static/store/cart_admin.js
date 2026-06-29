// подсветка строк неактивных корзин в списке
document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('#result_list tbody tr').forEach(function (row) {
        if (row.textContent.includes('Неактивна')) {
            row.style.background = '#fbeaea';
        }
    });
});
