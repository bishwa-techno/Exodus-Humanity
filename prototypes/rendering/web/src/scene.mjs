export const presets={low:[64,32],medium:[128,128],high:[192,128]};
export function sphere(longitudes,latitudes){
  const vertices=[],indices=[];
  for(let j=0;j<=latitudes;j++)for(let i=0;i<=longitudes;i++){
    const p=j*Math.PI/latitudes,a=i*2*Math.PI/longitudes;
    const n=[Math.sin(p)*Math.cos(a),Math.cos(p),Math.sin(p)*Math.sin(a)];vertices.push(...n,...n);
  }
  for(let j=0;j<latitudes;j++)for(let i=0;i<longitudes;i++){
    const a=j*(longitudes+1)+i,b=a+longitudes+1;indices.push(a,b,a+1,a+1,b,b+1);
  }
  return {vertices:new Float32Array(vertices),indices:new Uint32Array(indices)};
}
export function summarize(values){
  if(!values.length)return null;
  const sorted=[...values].sort((a,b)=>a-b),median=sorted[Math.floor(sorted.length/2)];
  return {frames:values.length,median_fps:1000/median,p95_frame_ms:sorted[Math.ceil(sorted.length*.95)-1],
    frame_drops_over_50ms:values.filter(x=>x>50).length};
}
