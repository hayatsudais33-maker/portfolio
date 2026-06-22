(function(){
  const canvas=document.getElementById('hCanvas');
  if(!canvas||typeof THREE==='undefined') return;
  const W=window.innerWidth,H=window.innerHeight;
  const scene=new THREE.Scene();
  const cam=new THREE.PerspectiveCamera(55,W/H,.1,1000);
  cam.position.set(0,0,30);
  const renderer=new THREE.WebGLRenderer({canvas,alpha:true,antialias:true});
  renderer.setSize(W,H);
  renderer.setPixelRatio(Math.min(devicePixelRatio,2));

  /* PARTICLES with shader */
  const N=2500;
  const positions=new Float32Array(N*3);
  const colors=new Float32Array(N*3);
  const sizes=new Float32Array(N);
  const palettes=[[0,1,.53],[0,.85,.45],[0,.95,1],[1,1,1],[.6,.8,1]];
  for(let i=0;i<N;i++){
    positions[i*3]=(Math.random()-.5)*110;
    positions[i*3+1]=(Math.random()-.5)*80;
    positions[i*3+2]=(Math.random()-.5)*55;
    const c=palettes[Math.floor(Math.random()*palettes.length)];
    colors[i*3]=c[0];colors[i*3+1]=c[1];colors[i*3+2]=c[2];
    sizes[i]=Math.random()*2.2+.4;
  }
  const pGeo=new THREE.BufferGeometry();
  pGeo.setAttribute('position',new THREE.BufferAttribute(positions,3));
  pGeo.setAttribute('color',new THREE.BufferAttribute(colors,3));
  pGeo.setAttribute('size',new THREE.BufferAttribute(sizes,1));
  const pMat=new THREE.ShaderMaterial({
    uniforms:{t:{value:0}},
    vertexShader:`
      attribute float size;attribute vec3 color;
      varying vec3 vCol;varying float vA;
      uniform float t;
      void main(){
        vCol=color;
        vec3 p=position;
        p.y+=sin(t*.25+position.x*.04)*0.4;
        p.x+=cos(t*.18+position.z*.04)*0.3;
        p.z+=sin(t*.12+position.y*.04)*0.2;
        vec4 mv=modelViewMatrix*vec4(p,1.);
        gl_PointSize=size*(300./-mv.z);
        vA=smoothstep(35.,0.,-mv.z);
        gl_Position=projectionMatrix*mv;
      }`,
    fragmentShader:`
      varying vec3 vCol;varying float vA;
      void main(){
        float d=length(gl_PointCoord-.5)*2.;
        if(d>1.) discard;
        float a=(1.-smoothstep(.3,1.,d))*vA*.75;
        gl_FragColor=vec4(vCol,a);
      }`,
    transparent:true,vertexColors:true,depthWrite:false
  });
  scene.add(new THREE.Points(pGeo,pMat));

  /* NODES */
  const nodes=[];
  const nGeo=new THREE.SphereGeometry(.2,10,10);
  for(let i=0;i<24;i++){
    const c=i%3===0?0x00ff88:i%3===1?0x00ddff:0x88aaff;
    const m=new THREE.Mesh(nGeo,new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:.8}));
    m.position.set((Math.random()-.5)*55,(Math.random()-.5)*38,(Math.random()-.5)*22);
    m.userData={ox:m.position.x,oy:m.position.y,oz:m.position.z,
      vx:(Math.random()-.5)*.016,vy:(Math.random()-.5)*.016};
    scene.add(m);nodes.push(m);
  }
  const lGrp=new THREE.Group();scene.add(lGrp);
  const lMat=new THREE.LineBasicMaterial({color:0x00ff88,transparent:true,opacity:.1});
  let lfr=0;
  function buildLines(){
    lGrp.clear();
    for(let i=0;i<nodes.length;i++)for(let j=i+1;j<nodes.length;j++){
      if(nodes[i].position.distanceTo(nodes[j].position)<15){
        lGrp.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints([nodes[i].position,nodes[j].position]),lMat));
      }
    }
  }

  /* WIREFRAMES */
  const wires=[];
  [[new THREE.IcosahedronGeometry(2.8,0),.006,.01,.004],
   [new THREE.OctahedronGeometry(2.2,0),.008,.005,.007],
   [new THREE.TorusGeometry(2.5,.06,8,50),.004,.009,.003],
   [new THREE.BoxGeometry(2.8,2.8,2.8),.007,.006,.008],
   [new THREE.TetrahedronGeometry(2.2,0),.009,.007,.005]
  ].forEach(([geo,rx,ry,rz],i)=>{
    const m=new THREE.Mesh(geo,new THREE.MeshBasicMaterial({color:0x00ff88,wireframe:true,transparent:true,opacity:.055+Math.random()*.04}));
    m.position.set((Math.random()-.5)*55,(Math.random()-.5)*35,(Math.random()-.5)*18);
    m.userData={rx,ry,rz};scene.add(m);wires.push(m);
  });

  /* RINGS */
  [1,0,2].forEach((c,i)=>{
    const colors=[0x00ff88,0x00ccff,0x8866ff];
    const g=new THREE.TorusGeometry(12+i*6,.04,8,80);
    const m=new THREE.Mesh(g,new THREE.MeshBasicMaterial({color:colors[c],transparent:true,opacity:.05+i*.02}));
    m.rotation.x=Math.random()*Math.PI;m.rotation.y=Math.random()*Math.PI;
    m.userData={rx:.001+i*.001,ry:.002+i*.0005};
    scene.add(m);wires.push(m);
  });

  let mx=0,my=0;
  document.addEventListener('mousemove',e=>{mx=(e.clientX/innerWidth-.5)*2;my=(e.clientY/innerHeight-.5)*2});
  window.addEventListener('resize',()=>{cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix();renderer.setSize(innerWidth,innerHeight)});

  let fr=0;
  (function tick(){
    requestAnimationFrame(tick);fr++;
    pMat.uniforms.t.value=fr*.016;
    cam.position.x+=(mx*5-cam.position.x)*.022;
    cam.position.y+=(-my*3-cam.position.y)*.022;
    cam.lookAt(0,0,0);
    nodes.forEach(n=>{
      n.position.x+=n.userData.vx;n.position.y+=n.userData.vy;
      n.position.x+=(n.userData.ox-n.position.x)*.002;
      n.position.y+=(n.userData.oy-n.position.y)*.002;
    });
    if(fr%18===0) buildLines();
    wires.forEach(w=>{if(w.userData.rx){w.rotation.x+=w.userData.rx;w.rotation.y+=w.userData.ry;if(w.userData.rz)w.rotation.z+=w.userData.rz}});
    renderer.render(scene,cam);
  })();
})();
