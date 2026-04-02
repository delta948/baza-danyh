// JavaScript for Database Viewer

$(document).ready(function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'))
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl)
    });

    // Add fade-in animation to cards
    $('.card').addClass('fade-in');

    // Auto-refresh stats every 30 seconds
    setInterval(function() {
        if (window.location.pathname === '/') {
            loadStats();
        }
    }, 30000);

    // Handle delete confirmations
    $('.btn-danger').on('click', function(e) {
        if (!confirm('Вы уверены, что хотите удалить этот элемент?')) {
            e.preventDefault();
        }
    });

    // Handle form submissions
    $('form').on('submit', function(e) {
        var submitBtn = $(this).find('button[type="submit"]');
        submitBtn.prop('disabled', true);
        submitBtn.html('<span class="spinner"></span> Сохранение...');
        
        // Re-enable button after 3 seconds if form doesn't submit
        setTimeout(function() {
            submitBtn.prop('disabled', false);
            submitBtn.html(submitBtn.data('original-text') || 'Отправить');
        }, 3000);
    });

    // Store original button text
    $('button[type="submit"]').each(function() {
        $(this).data('original-text', $(this).html());
    });

    // Search functionality (if implemented)
    $('#searchInput').on('input', function() {
        var searchTerm = $(this).val().toLowerCase();
        $('tbody tr').each(function() {
            var rowText = $(this).text().toLowerCase();
            $(this).toggle(rowText.includes(searchTerm));
        });
    });

    // Sort table functionality
    $('.sortable').on('click', function() {
        var table = $(this).parents('table').eq(0);
        var rows = table.find('tr:gt(0)').toArray().sort(comparer($(this).index()));
        this.asc = !this.asc;
        if (!this.asc) rows = rows.reverse();
        for (var i = 0; i < rows.length; i++) {
            table.append(rows[i]);
        }
    });

    function comparer(index) {
        return function(a, b) {
            var valA = getCellValue(a, index);
            var valB = getCellValue(b, index);
            return $.isNumeric(valA) && $.isNumeric(valB) ? valA - valB : valA.toString().localeCompare(valB);
        }
    }

    function getCellValue(row, index) {
        return $(row).children('td').eq(index).text();
    }

    // Export table data functionality
    $('.export-btn').on('click', function() {
        var tableId = $(this).data('table');
        exportTableToCSV(tableId);
    });

    function exportTableToCSV(tableId) {
        var csv = [];
        var rows = document.getElementById(tableId).rows;
        
        for (var i = 0; i < rows.length; i++) {
            var row = [], cols = rows[i].querySelectorAll('td, th');
            
            for (var j = 0; j < cols.length; j++) {
                // Clean up text and remove HTML
                var text = cols[j].innerText.replace(/"/g, '""');
                row.push('"' + text + '"');
            }
            csv.push(row.join(','));
        }
        
        var csvFile = new Blob([csv.join('\n')], {type: 'text/csv'});
        var downloadLink = document.createElement('a');
        downloadLink.download = tableId + '_export.csv';
        downloadLink.href = window.URL.createObjectURL(csvFile);
        downloadLink.style.display = 'none';
        document.body.appendChild(downloadLink);
        downloadLink.click();
        document.body.removeChild(downloadLink);
    }

    // Notification system
    function showNotification(message, type = 'info') {
        var notification = $('<div class="alert alert-' + type + ' alert-dismissible fade show position-fixed" style="top: 20px; right: 20px; z-index: 1050;">' +
            message +
            '<button type="button" class="btn-close" data-bs-dismiss="alert"></button>' +
            '</div>');
        
        $('body').append(notification);
        
        // Auto-remove after 5 seconds
        setTimeout(function() {
            notification.fadeOut(500, function() {
                $(this).remove();
            });
        }, 5000);
    }

    // Make showNotification globally available
    window.showNotification = showNotification;

    // Loading states for buttons
    $('.btn').on('click', function() {
        var $this = $(this);
        if ($this.hasClass('loading-state')) {
            $this.prop('disabled', true);
            var originalText = $this.html();
            $this.html('<span class="spinner"></span> Загрузка...');
            
            setTimeout(function() {
                $this.prop('disabled', false);
                $this.html(originalText);
            }, 2000);
        }
    });

    // Smooth scroll for anchor links
    $('a[href^="#"]').on('click', function(event) {
        var target = $(this.getAttribute('href'));
        if (target.length) {
            event.preventDefault();
            $('html, body').stop().animate({
                scrollTop: target.offset().top - 70
            }, 1000);
        }
    });

    // Dynamic table row highlighting
    $('tbody tr').on('mouseenter', function() {
        $(this).addClass('table-active');
    }).on('mouseleave', function() {
        $(this).removeClass('table-active');
    });

    // Modal focus management
    $('.modal').on('shown.bs.modal', function() {
        $(this).find('input:visible:first').focus();
    });

    // Keyboard shortcuts
    $(document).on('keydown', function(e) {
        // Ctrl+N for new item (if on a list page)
        if (e.ctrlKey && e.key === 'n') {
            e.preventDefault();
            $('.modal').modal('show');
        }
        
        // Escape to close modal
        if (e.key === 'Escape') {
            $('.modal.show').modal('hide');
        }
    });

    // Form validation
    $('form[novalidate]').on('submit', function(e) {
        if (!this.checkValidity()) {
            e.preventDefault();
            e.stopPropagation();
        }
        $(this).addClass('was-validated');
    });

    // Auto-resize textareas
    $('textarea').on('input', function() {
        this.style.height = 'auto';
        this.style.height = (this.scrollHeight) + 'px';
    });

    // Initialize tooltips for dynamic content
    $(document).on('DOMNodeInserted', function(e) {
        var tooltips = $(e.target).find('[data-bs-toggle="tooltip"]');
        tooltips.each(function() {
            new bootstrap.Tooltip(this);
        });
    });
});

// Utility functions
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

function formatDate(dateString) {
    return new Date(dateString).toLocaleDateString();
}

function truncateText(text, maxLength) {
    if (text.length <= maxLength) return text;
    return text.substr(0, maxLength) + '...';
}

// Make utility functions globally available
window.formatCurrency = formatCurrency;
window.formatDate = formatDate;
window.truncateText = truncateText;
