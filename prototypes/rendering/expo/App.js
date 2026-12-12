// Reviewable 01D.3 probe. Runtime/dependency setup is gated on the actual Expo Go SDK.
import React,{useRef,useState} from 'react';
import {View,Text,Button,TextInput,ScrollView,Share} from 'react-native';
import {SafeAreaView,SafeAreaProvider} from 'react-native-safe-area-context';
import {WebView} from 'react-native-webview';
import {createCaptureGate} from './capture-gate.mjs';

export default function App(){
 const capture=useRef(null);if(!capture.current)capture.current=createCaptureGate();const requestedMode=useRef('js');
 const web=useRef(null),sequence=useRef(0),[origin,setOrigin]=useState(''),[active,setActive]=useState(''),[status,setStatus]=useState('Enter the approved trusted HTTPS origin'),[result,setResult]=useState('');
 const validOrigin=value=>{try{const u=new URL(value);return u.protocol==='https:'&&!u.username&&!u.password&&!u.search&&!u.hash&&u.pathname==='/'?u.origin:null;}catch{return null;}};
 const approved=url=>{try{const u=new URL(url);return u.origin===active&&u.pathname==='/poc/';}catch{return false;}};
 function invalidate(message){capture.current.invalidate();setResult('');setStatus(message);}
 function send(command,value){if(!active||!web.current)return;const id='native-'+(++sequence.current);invalidate(command==='diagnostics'?'Requesting a fresh report...':'Wait for the scene, then tap Get diagnostics');if(command==='mode')requestedMode.current=value;if(command==='diagnostics')capture.current.begin(id);const m=JSON.stringify({v:1,kind:'command',id,command,value});
 web.current.injectJavaScript('window.GenesisBridge?.receive('+JSON.stringify(m)+','+JSON.stringify(active)+');true;');}
 function message(event){if(!approved(event.nativeEvent.url))return;const raw=event.nativeEvent.data;if(typeof raw!=='string'||raw.length>32768)return;
 try{const m=JSON.parse(raw);if(m.v!==1||m.kind!=='diagnostics'||typeof m.id!=='string'||m.id.length>64||!m.report||typeof m.report!=='object')return;if(!capture.current.accept(m.id))return;if(m.report.full_report_required){setStatus('Full report too large; use Export JSON in the scene.');return;}if(m.report.mode!==requestedMode.current){setStatus('Mode switch not captured yet: expected '+requestedMode.current+', got '+m.report.mode+'. Wait and tap Get diagnostics again.');return;}setResult(JSON.stringify({schema_version:1,host:'Expo Go / WKWebView development shell',report:m.report},null,2));setStatus('Fresh '+String(m.report.mode).toUpperCase()+' report captured. Share result is ready.');}catch{setStatus('Rejected invalid diagnostics');}}
 return <SafeAreaProvider><SafeAreaView style={{flex:1,backgroundColor:'#071321'}}><ScrollView style={{maxHeight:210}}><Text style={{color:'white'}}>Genesis 01D - Expo WebView probe</Text>
 <TextInput autoCapitalize="none" autoCorrect={false} placeholder="https://approved-host:8443" placeholderTextColor="#aaa" value={origin} onChangeText={setOrigin} style={{backgroundColor:'white',minHeight:40}}/>
 <Button title="Load approved origin" onPress={()=>{const v=validOrigin(origin);if(!v){setStatus('HTTPS origin only; no path, credentials or query');return;}requestedMode.current='js';invalidate('Loading approved origin; capture fresh diagnostics after rendering');setActive(v);}}/>
 <View style={{flexDirection:'row',flexWrap:'wrap'}}>{['js','wasm'].map(v=><Button key={v} title={v} onPress={()=>send('mode',v)}/>)}{['low','medium','high'].map(v=><Button key={v} title={v} onPress={()=>send('quality',v)}/>)}
 <Button title="Reset" onPress={()=>send('reset')}/><Button title="Get diagnostics" onPress={()=>send('diagnostics')}/><Button title="Reload" onPress={()=>{invalidate('Reloading; capture fresh diagnostics after rendering');web.current?.reload();}}/><Button title="Share result" disabled={!result} onPress={()=>Share.share({message:result})}/></View><Text style={{color:'white'}}>{status}</Text></ScrollView>
 {active?<WebView key={active} ref={web} source={{uri:active+'/poc/?mode=js'}} originWhitelist={[active]} onShouldStartLoadWithRequest={r=>approved(r.url)} onMessage={message} onLoadStart={e=>{if(approved(e.nativeEvent.url)){requestedMode.current=new URL(e.nativeEvent.url).searchParams.get('mode')==='wasm'?'wasm':'js';invalidate('Scene loading; wait, then tap Get diagnostics');}}} javaScriptEnabled mixedContentMode="never" allowFileAccess={false} allowUniversalAccessFromFileURLs={false} setSupportMultipleWindows={false} onError={e=>invalidate('WebView failed: '+e.nativeEvent.description)} onContentProcessDidTerminate={()=>invalidate('WebView process terminated; tap Reload to recover')}/>:null}</SafeAreaView></SafeAreaProvider>;
}
