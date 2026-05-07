const revealObserver = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (entry.isIntersecting) entry.target.classList.add("visible");
  });
}, { threshold: 0.14 });

document.querySelectorAll("[data-reveal]").forEach((node) => revealObserver.observe(node));

const canvas = document.getElementById("dealScene");
if (canvas && window.THREE) {
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(46, 1, 0.1, 100);
  camera.position.set(0, 0.8, 8);

  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

  const group = new THREE.Group();
  scene.add(group);

  const boxGeo = new THREE.BoxGeometry(1.45, 1.45, 1.45);
  const materials = [
    new THREE.MeshStandardMaterial({ color: 0xff7a1a, roughness: 0.32, metalness: 0.26 }),
    new THREE.MeshStandardMaterial({ color: 0x05b579, roughness: 0.38, metalness: 0.18 }),
    new THREE.MeshStandardMaterial({ color: 0xd8ff6f, roughness: 0.28, metalness: 0.22 }),
  ];

  for (let i = 0; i < 9; i += 1) {
    const mesh = new THREE.Mesh(boxGeo, materials[i % materials.length]);
    const angle = (i / 9) * Math.PI * 2;
    const radius = 2.1 + (i % 3) * 0.78;
    mesh.position.set(Math.cos(angle) * radius, Math.sin(angle * 1.4) * 1.2, Math.sin(angle) * radius);
    mesh.rotation.set(angle, angle * 0.45, angle * 0.2);
    group.add(mesh);
  }

  const ring = new THREE.Mesh(
    new THREE.TorusGeometry(3.6, 0.025, 16, 160),
    new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.34 })
  );
  ring.rotation.x = Math.PI / 2;
  scene.add(ring);

  const light = new THREE.PointLight(0xffffff, 5.8, 40);
  light.position.set(2, 4, 5);
  scene.add(light);
  scene.add(new THREE.AmbientLight(0xffffff, 1.35));

  const resize = () => {
    const rect = canvas.getBoundingClientRect();
    renderer.setSize(rect.width, rect.height, false);
    camera.aspect = rect.width / rect.height;
    camera.updateProjectionMatrix();
  };
  window.addEventListener("resize", resize);
  resize();

  const animate = () => {
    requestAnimationFrame(animate);
    group.rotation.y += 0.009;
    group.rotation.x = Math.sin(Date.now() * 0.0007) * 0.18;
    group.children.forEach((mesh, index) => {
      mesh.rotation.x += 0.006 + index * 0.0007;
      mesh.rotation.y += 0.01;
      mesh.position.y += Math.sin(Date.now() * 0.0016 + index) * 0.002;
    });
    ring.rotation.z += 0.006;
    renderer.render(scene, camera);
  };
  animate();
}
