/**
 * PlantKart Botanical 3D Interactive Scripts
 * ADBT Polyglot Persistence E-Commerce Management System
 */

document.addEventListener('DOMContentLoaded', () => {

  // =========================================================================
  // 1. Interactive 3D Tilt Effect on Cards
  // =========================================================================
  const tiltCards = document.querySelectorAll('.product-card, .category-card, .pedestal-box, .tilt-3d');

  tiltCards.forEach(card => {
    // Add glare layer if not present
    let glare = card.querySelector('.card-glare');
    if (!glare) {
      glare = document.createElement('div');
      glare.className = 'card-glare';
      card.appendChild(glare);
    }

    card.addEventListener('mousemove', (e) => {
      const rect = card.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;

      const centerX = rect.width / 2;
      const centerY = rect.height / 2;

      // Calculate tilt angles (max 12 deg)
      const rotateX = ((y - centerY) / centerY) * -10;
      const rotateY = ((x - centerX) / centerX) * 10;

      card.style.transform = `perspective(1000px) rotateX(${rotateX.toFixed(2)}deg) rotateY(${rotateY.toFixed(2)}deg) scale3d(1.02, 1.02, 1.02)`;
      
      // Update dynamic light glare
      const glareX = (x / rect.width) * 100;
      const glareY = (y / rect.height) * 100;
      card.style.setProperty('--glare-x', `${glareX}%`);
      card.style.setProperty('--glare-y', `${glareY}%`);
    });

    card.addEventListener('mouseleave', () => {
      card.style.transform = 'perspective(1000px) rotateX(0deg) rotateY(0deg) scale3d(1, 1, 1)';
      card.style.transition = 'transform 0.4s ease';
    });

    card.addEventListener('mouseenter', () => {
      card.style.transition = 'none';
    });
  });

  // =========================================================================
  // 2. Auto-dismiss Flash Alerts after 5 seconds
  // =========================================================================
  const flashAlerts = document.querySelectorAll('.alert-pk');
  flashAlerts.forEach(alert => {
    setTimeout(() => {
      alert.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
      alert.style.opacity = '0';
      alert.style.transform = 'translateY(-10px)';
      setTimeout(() => alert.remove(), 500);
    }, 5000);
  });

  // =========================================================================
  // 3. Quantity input boundaries validation
  // =========================================================================
  const qtyInputs = document.querySelectorAll('input[type="number"][name^="qty_"], #qty_input');
  qtyInputs.forEach(input => {
    input.addEventListener('change', () => {
      const min = parseInt(input.getAttribute('min') || '1', 10);
      const max = parseInt(input.getAttribute('max') || '999', 10);
      let val = parseInt(input.value, 10);
      if (isNaN(val) || val < min) {
        input.value = min;
      } else if (val > max) {
        input.value = max;
      }
    });
  });

  // =========================================================================
  // 4. "My Virtual Garden" Storage & Care Helper
  // =========================================================================
  window.addToGarden = function(productId, plantName, wateringSchedule, imageUrl) {
    let garden = JSON.parse(localStorage.getItem('plantkart_garden') || '[]');
    const existing = garden.find(item => item.id === productId);
    if (!existing) {
      garden.push({
        id: productId,
        name: plantName,
        watering: wateringSchedule,
        image: imageUrl,
        lastWatered: new Date().toISOString(),
        waterCount: 1
      });
      localStorage.setItem('plantkart_garden', JSON.stringify(garden));
      alert(`🌱 "${plantName}" has been added to your Virtual Garden!`);
      renderGardenUI();
    } else {
      alert(`🌱 "${plantName}" is already growing in your Virtual Garden!`);
    }
  };

  window.waterGardenPlant = function(productId) {
    let garden = JSON.parse(localStorage.getItem('plantkart_garden') || '[]');
    const plant = garden.find(item => item.id === productId);
    if (plant) {
      plant.lastWatered = new Date().toISOString();
      plant.waterCount = (plant.waterCount || 1) + 1;
      localStorage.setItem('plantkart_garden', JSON.stringify(garden));
      renderGardenUI();
    }
  };

  window.removeFromGarden = function(productId) {
    let garden = JSON.parse(localStorage.getItem('plantkart_garden') || '[]');
    garden = garden.filter(item => item.id !== productId);
    localStorage.setItem('plantkart_garden', JSON.stringify(garden));
    renderGardenUI();
  };

  function renderGardenUI() {
    const gardenContainer = document.getElementById('garden-plants-grid');
    if (!gardenContainer) return;

    let garden = JSON.parse(localStorage.getItem('plantkart_garden') || '[]');
    if (garden.length === 0) {
      gardenContainer.innerHTML = `
        <div style="grid-column: 1/-1; background:#ffffff; border:1px solid var(--pk-border); border-radius:var(--radius-lg); padding:48px 24px; text-align:center;">
          <i class="fa-solid fa-seedling" style="font-size:3rem; color:var(--pk-mint); margin-bottom:16px;"></i>
          <h3 style="font-size:1.4rem; margin-bottom:8px;">Your Virtual Garden is Empty</h3>
          <p style="color:var(--pk-text-muted); margin-bottom:20px;">Add plants from the catalog to track daily watering schedules and care logs.</p>
          <a href="/products" class="btn-pk-primary">Browse & Adopt Plants</a>
        </div>
      `;
      return;
    }

    gardenContainer.innerHTML = garden.map(p => {
      const last = new Date(p.lastWatered);
      const now = new Date();
      const diffHours = Math.round((now - last) / (1000 * 60 * 60));
      const needsWater = diffHours > 48;

      return `
        <div class="product-card" style="padding:0; overflow:hidden;">
          <div style="position:relative; height:200px; overflow:hidden;">
            <img src="${p.image}" alt="${p.name}" style="width:100%; height:100%; object-fit:cover;">
            <span class="badge-chip" style="position:absolute; top:12px; right:12px; background:${needsWater ? '#e03131' : '#2d6a4f'}; color:#ffffff;">
              ${needsWater ? '💧 Needs Water' : '✨ Well Hydrated'}
            </span>
          </div>
          <div style="padding:18px;">
            <h3 style="font-size:1.15rem; margin-bottom:6px;">${p.name}</h3>
            <p style="font-size:0.85rem; color:var(--pk-text-muted); margin-bottom:12px;">
              <i class="fa-solid fa-droplet" style="color:var(--pk-mint);"></i> ${p.watering}
            </p>
            <div style="font-size:0.8rem; color:var(--pk-forest); margin-bottom:14px; background:#f8faf8; padding:8px 12px; border-radius:8px; border:1px solid var(--pk-border);">
              Last watered: <strong>${diffHours < 1 ? 'Just now' : diffHours + ' hours ago'}</strong> (Total: ${p.waterCount || 1} times)
            </div>
            <div style="display:flex; gap:8px;">
              <button onclick="waterGardenPlant(${p.id})" class="btn-pk-primary" style="flex:1; padding:8px 12px; font-size:0.85rem; justify-content:center;">
                <i class="fa-solid fa-shower"></i> Water Now
              </button>
              <button onclick="removeFromGarden(${p.id})" style="background:#ffe3e3; color:#c92a2a; border:none; padding:8px 12px; border-radius:var(--radius-pill); cursor:pointer; font-weight:700;">
                <i class="fa-solid fa-trash"></i>
              </button>
            </div>
          </div>
        </div>
      `;
    }).join('');
  }

  // Initial garden render if on garden page
  renderGardenUI();

  console.log('[PlantKart] 3D Tilt Engine & Botanical Scripts Initialized.');
});
