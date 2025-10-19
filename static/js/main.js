/**
 * 🌸 AROMARTE - Perfumaria para Ambientes
 * JavaScript para Interatividade e Funcionalidades Modernas
 */

// Aguarda o DOM carregar
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

// ==========================================================================
// INICIALIZAÇÃO
// ==========================================================================
function initializeApp() {
    initMobileMenu();
    initFlashMessages();
    initSmoothScrolling();
    initFormValidations();
    initQuantityButtons();
    initCartFunctionality();
    initNewsletterForm();
    initScrollAnimations();
    initTooltips();
}

// ==========================================================================
// MENU MOBILE
// ==========================================================================
function initMobileMenu() {
    const toggleButton = document.querySelector('.mobile-menu-toggle');
    const mobileMenu = document.querySelector('.nav-mobile');
    
    if (toggleButton && mobileMenu) {
        toggleButton.addEventListener('click', function() {
            mobileMenu.classList.toggle('active');
            toggleMenuIcon(toggleButton);
        });
        
        // Fechar menu ao clicar em link
        const mobileLinks = mobileMenu.querySelectorAll('a');
        mobileLinks.forEach(link => {
            link.addEventListener('click', () => {
                mobileMenu.classList.remove('active');
                resetMenuIcon(toggleButton);
            });
        });
        
        // Fechar menu ao redimensionar tela
        window.addEventListener('resize', () => {
            if (window.innerWidth >= 768) {
                mobileMenu.classList.remove('active');
                resetMenuIcon(toggleButton);
            }
        });
    }
}

function toggleMenuIcon(button) {
    const spans = button.querySelectorAll('span');
    const isActive = button.classList.contains('active');
    
    if (isActive) {
        spans[0].style.transform = 'rotate(0) translateY(0)';
        spans[1].style.opacity = '1';
        spans[2].style.transform = 'rotate(0) translateY(0)';
        button.classList.remove('active');
    } else {
        spans[0].style.transform = 'rotate(45deg) translateY(6px)';
        spans[1].style.opacity = '0';
        spans[2].style.transform = 'rotate(-45deg) translateY(-6px)';
        button.classList.add('active');
    }
}

function resetMenuIcon(button) {
    const spans = button.querySelectorAll('span');
    spans[0].style.transform = 'rotate(0) translateY(0)';
    spans[1].style.opacity = '1';
    spans[2].style.transform = 'rotate(0) translateY(0)';
    button.classList.remove('active');
}

// ==========================================================================
// MENSAGENS FLASH
// ==========================================================================
function initFlashMessages() {
    const flashMessages = document.querySelectorAll('.flash-message');
    
    flashMessages.forEach(message => {
        // Auto-fechar após 5 segundos
        setTimeout(() => {
            hideFlashMessage(message);
        }, 5000);
        
        // Botão de fechar
        const closeButton = message.querySelector('.flash-close');
        if (closeButton) {
            closeButton.addEventListener('click', () => {
                hideFlashMessage(message);
            });
        }
    });
}

function hideFlashMessage(message) {
    message.style.animation = 'slideOut 0.3s ease-out forwards';
    setTimeout(() => {
        message.remove();
    }, 300);
}

function showFlashMessage(type, text) {
    const flashContainer = document.querySelector('.flash-messages') || createFlashContainer();
    
    const message = document.createElement('div');
    message.className = `flash-message flash-${type}`;
    message.innerHTML = `
        <i class="fas fa-${getFlashIcon(type)}"></i>
        <span>${text}</span>
        <button type="button" class="flash-close">
            <i class="fas fa-times"></i>
        </button>
    `;
    
    flashContainer.appendChild(message);
    
    // Inicializar eventos para a nova mensagem
    initFlashMessages();
}

function createFlashContainer() {
    const container = document.createElement('div');
    container.className = 'flash-messages';
    document.body.appendChild(container);
    return container;
}

function getFlashIcon(type) {
    const icons = {
        success: 'check-circle',
        error: 'exclamation-circle',
        warning: 'exclamation-triangle',
        info: 'info-circle'
    };
    return icons[type] || 'info-circle';
}

// ==========================================================================
// SCROLL SUAVE
// ==========================================================================
function initSmoothScrolling() {
    const links = document.querySelectorAll('a[href^="#"]');
    
    links.forEach(link => {
        link.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            if (href === '#') return;
            
            const target = document.querySelector(href);
            if (target) {
                e.preventDefault();
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

// ==========================================================================
// VALIDAÇÃO DE FORMULÁRIOS
// ==========================================================================
function initFormValidations() {
    const forms = document.querySelectorAll('form[data-validate]');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            if (!validateForm(this)) {
                e.preventDefault();
            }
        });
        
        // Validação em tempo real
        const inputs = form.querySelectorAll('input, textarea, select');
        inputs.forEach(input => {
            input.addEventListener('blur', () => validateField(input));
            input.addEventListener('input', () => clearFieldError(input));
        });
    });
}

function validateForm(form) {
    const fields = form.querySelectorAll('[required], [data-validate]');
    let isValid = true;
    
    fields.forEach(field => {
        if (!validateField(field)) {
            isValid = false;
        }
    });
    
    return isValid;
}

function validateField(field) {
    const value = field.value.trim();
    const type = field.type;
    const required = field.hasAttribute('required');
    
    // Limpar erros anteriores
    clearFieldError(field);
    
    // Campo obrigatório
    if (required && !value) {
        showFieldError(field, 'Este campo é obrigatório');
        return false;
    }
    
    // Se campo vazio e não obrigatório, é válido
    if (!value) return true;
    
    // Validações específicas por tipo
    switch (type) {
        case 'email':
            if (!isValidEmail(value)) {
                showFieldError(field, 'Digite um email válido');
                return false;
            }
            break;
            
        case 'password':
            if (value.length < 6) {
                showFieldError(field, 'A senha deve ter pelo menos 6 caracteres');
                return false;
            }
            break;
            
        case 'tel':
            if (!isValidPhone(value)) {
                showFieldError(field, 'Digite um telefone válido');
                return false;
            }
            break;
    }
    
    // Validação de confirmação de senha
    if (field.dataset.validate === 'password-confirm') {
        const passwordField = document.querySelector('input[type="password"]');
        if (passwordField && value !== passwordField.value) {
            showFieldError(field, 'As senhas não coincidem');
            return false;
        }
    }
    
    return true;
}

function showFieldError(field, message) {
    field.classList.add('error');
    
    // Remover mensagem de erro existente
    const existingError = field.parentNode.querySelector('.field-error');
    if (existingError) {
        existingError.remove();
    }
    
    // Adicionar nova mensagem de erro
    const errorElement = document.createElement('div');
    errorElement.className = 'field-error';
    errorElement.textContent = message;
    field.parentNode.appendChild(errorElement);
}

function clearFieldError(field) {
    field.classList.remove('error');
    const errorElement = field.parentNode.querySelector('.field-error');
    if (errorElement) {
        errorElement.remove();
    }
}

function isValidEmail(email) {
    const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return regex.test(email);
}

function isValidPhone(phone) {
    const regex = /^[\d\s\(\)\-\+]{10,}$/;
    return regex.test(phone);
}

// ==========================================================================
// BOTÕES DE QUANTIDADE
// ==========================================================================
function initQuantityButtons() {
    const quantityControls = document.querySelectorAll('.quantity-control');
    
    quantityControls.forEach(control => {
        const decreaseBtn = control.querySelector('.quantity-decrease');
        const increaseBtn = control.querySelector('.quantity-increase');
        const input = control.querySelector('.quantity-input');
        
        if (decreaseBtn && increaseBtn && input) {
            decreaseBtn.addEventListener('click', () => {
                const currentValue = parseInt(input.value);
                const minValue = parseInt(input.min) || 1;
                if (currentValue > minValue) {
                    input.value = currentValue - 1;
                    input.dispatchEvent(new Event('change'));
                }
            });
            
            increaseBtn.addEventListener('click', () => {
                const currentValue = parseInt(input.value);
                const maxValue = parseInt(input.max) || 999;
                if (currentValue < maxValue) {
                    input.value = currentValue + 1;
                    input.dispatchEvent(new Event('change'));
                }
            });
            
            input.addEventListener('change', () => {
                const value = parseInt(input.value);
                const min = parseInt(input.min) || 1;
                const max = parseInt(input.max) || 999;
                
                if (isNaN(value) || value < min) {
                    input.value = min;
                } else if (value > max) {
                    input.value = max;
                }
            });
        }
    });
}

// ==========================================================================
// FUNCIONALIDADE DO CARRINHO
// ==========================================================================
function initCartFunctionality() {
    // Botões "Adicionar ao Carrinho"
    const addToCartButtons = document.querySelectorAll('.btn-add-to-cart');
    addToCartButtons.forEach(button => {
        button.addEventListener('click', handleAddToCart);
    });
    
    // Botões de remover do carrinho
    const removeButtons = document.querySelectorAll('.btn-remove-from-cart');
    removeButtons.forEach(button => {
        button.addEventListener('click', handleRemoveFromCart);
    });
    
    // Atualizar quantidade no carrinho
    const cartQuantityInputs = document.querySelectorAll('.cart-quantity-input');
    cartQuantityInputs.forEach(input => {
        input.addEventListener('change', handleCartQuantityChange);
    });
}

function handleAddToCart(e) {
    e.preventDefault();
    
    const button = e.target;
    const productId = button.dataset.productId;
    const quantity = getProductQuantity(productId);
    
    // Animação de loading
    const originalText = button.textContent;
    button.textContent = 'Adicionando...';
    button.disabled = true;
    
    // Fazer requisição para adicionar ao carrinho
    fetch('/carrinho/adicionar', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-Requested-With': 'XMLHttpRequest'
        },
        body: JSON.stringify({
            product_id: productId,
            quantity: quantity
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            updateCartCount(data.cart_count);
            showFlashMessage('success', 'Produto adicionado ao carrinho!');
            
            // Animação de sucesso
            button.style.backgroundColor = '#4CAF50';
            button.textContent = 'Adicionado!';
            
            setTimeout(() => {
                button.style.backgroundColor = '';
                button.textContent = originalText;
                button.disabled = false;
            }, 2000);
        } else {
            showFlashMessage('error', data.message || 'Erro ao adicionar produto');
            button.textContent = originalText;
            button.disabled = false;
        }
    })
    .catch(error => {
        console.error('Erro:', error);
        showFlashMessage('error', 'Erro ao adicionar produto ao carrinho');
        button.textContent = originalText;
        button.disabled = false;
    });
}

function handleRemoveFromCart(e) {
    e.preventDefault();
    
    const button = e.target;
    const productId = button.dataset.productId;
    
    // Confirmar remoção
    if (!confirm('Deseja remover este produto do carrinho?')) {
        return;
    }
    
    fetch('/carrinho/remover', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-Requested-With': 'XMLHttpRequest'
        },
        body: JSON.stringify({
            product_id: productId
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            // Remover item da interface
            const cartItem = button.closest('.cart-item');
            if (cartItem) {
                cartItem.style.animation = 'slideOut 0.3s ease-out forwards';
                setTimeout(() => cartItem.remove(), 300);
            }
            
            updateCartCount(data.cart_count);
            updateCartTotal(data.cart_total);
            showFlashMessage('success', 'Produto removido do carrinho');
        } else {
            showFlashMessage('error', data.message || 'Erro ao remover produto');
        }
    })
    .catch(error => {
        console.error('Erro:', error);
        showFlashMessage('error', 'Erro ao remover produto do carrinho');
    });
}

function handleCartQuantityChange(e) {
    const input = e.target;
    const productId = input.dataset.productId;
    const quantity = parseInt(input.value);
    
    fetch('/carrinho/atualizar', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-Requested-With': 'XMLHttpRequest'
        },
        body: JSON.stringify({
            product_id: productId,
            quantity: quantity
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            updateCartCount(data.cart_count);
            updateCartTotal(data.cart_total);
            
            // Atualizar preço do item
            const cartItem = input.closest('.cart-item');
            if (cartItem) {
                const itemTotal = cartItem.querySelector('.item-total');
                if (itemTotal) {
                    itemTotal.textContent = `R$ ${data.item_total.toFixed(2)}`;
                }
            }
        } else {
            showFlashMessage('error', data.message || 'Erro ao atualizar quantidade');
            // Reverter valor
            input.value = input.dataset.originalValue || 1;
        }
    })
    .catch(error => {
        console.error('Erro:', error);
        showFlashMessage('error', 'Erro ao atualizar carrinho');
        input.value = input.dataset.originalValue || 1;
    });
}

function getProductQuantity(productId) {
    const quantityInput = document.querySelector(`input[data-product-id="${productId}"]`);
    return quantityInput ? parseInt(quantityInput.value) : 1;
}

function updateCartCount(count) {
    const cartCountElements = document.querySelectorAll('.cart-count');
    cartCountElements.forEach(element => {
        element.textContent = count;
        element.style.display = count > 0 ? 'flex' : 'none';
    });
}

function updateCartTotal(total) {
    const cartTotalElements = document.querySelectorAll('.cart-total');
    cartTotalElements.forEach(element => {
        element.textContent = `R$ ${total.toFixed(2)}`;
    });
}

// ==========================================================================
// FORMULÁRIO DE NEWSLETTER
// ==========================================================================
function initNewsletterForm() {
    const form = document.querySelector('.newsletter-form');
    if (form) {
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const email = form.querySelector('input[type="email"]').value;
            const button = form.querySelector('button[type="submit"]');
            
            if (!isValidEmail(email)) {
                showFlashMessage('error', 'Digite um email válido');
                return;
            }
            
            // Animação de loading
            const originalText = button.textContent;
            button.textContent = 'Cadastrando...';
            button.disabled = true;
            
            // Simular requisição (substituir pela implementação real)
            setTimeout(() => {
                showFlashMessage('success', 'Email cadastrado com sucesso!');
                form.reset();
                button.textContent = originalText;
                button.disabled = false;
            }, 1000);
        });
    }
}

// ==========================================================================
// ANIMAÇÕES DE SCROLL
// ==========================================================================
function initScrollAnimations() {
    const animatedElements = document.querySelectorAll('[data-animate]');
    
    if ('IntersectionObserver' in window) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('animate-in');
                    observer.unobserve(entry.target);
                }
            });
        }, {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        });
        
        animatedElements.forEach(element => {
            observer.observe(element);
        });
    } else {
        // Fallback para navegadores antigos
        animatedElements.forEach(element => {
            element.classList.add('animate-in');
        });
    }
}

// ==========================================================================
// TOOLTIPS
// ==========================================================================
function initTooltips() {
    const tooltipElements = document.querySelectorAll('[data-tooltip]');
    
    tooltipElements.forEach(element => {
        element.addEventListener('mouseenter', showTooltip);
        element.addEventListener('mouseleave', hideTooltip);
    });
}

function showTooltip(e) {
    const element = e.target;
    const text = element.dataset.tooltip;
    
    if (!text) return;
    
    const tooltip = document.createElement('div');
    tooltip.className = 'tooltip';
    tooltip.textContent = text;
    document.body.appendChild(tooltip);
    
    const rect = element.getBoundingClientRect();
    tooltip.style.left = rect.left + (rect.width / 2) - (tooltip.offsetWidth / 2) + 'px';
    tooltip.style.top = rect.top - tooltip.offsetHeight - 8 + 'px';
    
    element._tooltip = tooltip;
}

function hideTooltip(e) {
    const element = e.target;
    if (element._tooltip) {
        element._tooltip.remove();
        delete element._tooltip;
    }
}

// ==========================================================================
// UTILITÁRIOS
// ==========================================================================

// Debounce function
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Format currency
function formatCurrency(value) {
    return new Intl.NumberFormat('pt-BR', {
        style: 'currency',
        currency: 'BRL'
    }).format(value);
}

// Scroll to top
function scrollToTop() {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}

// ==========================================================================
// EXPORTAR FUNÇÕES GLOBAIS
// ==========================================================================
window.aromarte = {
    showFlashMessage,
    formatCurrency,
    scrollToTop,
    updateCartCount,
    updateCartTotal
};