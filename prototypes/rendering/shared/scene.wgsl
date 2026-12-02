// Illustrative display units; deliberately unrelated to scientific SI states.
struct Scene { camera: vec4f, clock: vec4f }
@group(0) @binding(0) var<uniform> scene: Scene;
struct Out { @builtin(position) clip: vec4f, @location(0) normal: vec3f, @location(1) local: vec3f, @location(2) body: f32 }
fn project(p: vec3f) -> vec4f {
    let y=scene.camera.y; let x=scene.camera.z;
    let q=vec3f(cos(y)*p.x+sin(y)*p.z,p.y,-sin(y)*p.x+cos(y)*p.z);
    let r=vec3f(q.x,cos(x)*q.y-sin(x)*q.z,sin(x)*q.y+cos(x)*q.z);
    let z=r.z+scene.camera.w;
    return vec4f(r.x*1.8/scene.camera.x,r.y*1.8,z*1.001-0.1,z);
}
@vertex fn vs_main(@location(0) p:vec3f,@location(1) n:vec3f,@builtin(instance_index) id:u32) -> Out {
    var center=vec3f(0.0); var scale=1.0;
    if(id>0u){ let i=f32(id); let a=scene.clock.x/(i+1.0)+i*0.9;
        let radius=1.8+i*0.52; center=vec3f(cos(a)*radius,0.0,sin(a)*radius); scale=0.10+i*0.018; }
    var o:Out; o.clip=project(p*scale+center); o.normal=n; o.local=p; o.body=f32(id); return o;
}
@fragment fn fs_main(o:Out)->@location(0) vec4f {
    let n=normalize(o.normal); let light=max(dot(n,normalize(vec3f(0.7,0.8,-0.6))),0.0);
    let noise=sin(o.local.x*23.0+sin(o.local.z*17.0)+scene.clock.y)*cos(o.local.y*19.0);
    let land=smoothstep(-0.1,0.25,noise);
    let base=mix(vec3f(0.025,0.12,0.38),vec3f(0.16,0.45,0.22),land);
    let rim=pow(1.0-abs(n.z),4.0)*vec3f(0.12,0.32,0.65);
    return vec4f(base*(0.12+0.88*light)+rim,1.0);
}
@vertex fn vs_orbit(@builtin(vertex_index) vertex:u32,@builtin(instance_index) id:u32)->Out {
    let segment=vertex/2u; let end=vertex%2u;
    let angle=f32(segment+end)*6.28318530718/256.0;
    let radius=1.8+f32(id+1u)*0.52;
    var o:Out; o.clip=project(vec3f(cos(angle)*radius,0.0,sin(angle)*radius));
    o.normal=vec3f(0.0);o.local=vec3f(0.0);o.body=0.0;return o;
}
@fragment fn fs_orbit()->@location(0) vec4f {return vec4f(0.11,0.25,0.38,1.0);}
