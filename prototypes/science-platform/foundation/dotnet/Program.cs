using System.Globalization;
using System.Numerics;
using System.Text.Json;
using System.Text.RegularExpressions;

// Independent .NET boundary reader. No invocation of Rust/Python validation.
static class Codec {
    static void Need(bool ok,string code){if(!ok)throw new InvalidDataException(code);}
    static void Obj(JsonElement x,string fields){Need(x.ValueKind==JsonValueKind.Object,"E_SCHEMA");var seen=new HashSet<string>();foreach(var p in x.EnumerateObject())Need(seen.Add(p.Name),"E_DUPLICATE");Need(seen.SetEquals(fields.Split(' ')),"E_SCHEMA");}
    static JsonElement P(JsonElement x,string k)=>x.GetProperty(k);
    static string S(JsonElement x,string k)=>P(x,k).GetString()??throw new InvalidDataException("E_SCHEMA");
    static void Id(string s)=>Need(Regex.IsMatch(s,"^[a-z0-9_.-]{1,64}$",RegexOptions.CultureInvariant),"E_ID");
    static double Number(JsonElement x){var n=x.GetDouble();Need(double.IsFinite(n),"E_FINITE");return n;}
    static JsonElement[] Arr(JsonElement x){Need(x.ValueKind==JsonValueKind.Array&&x.GetArrayLength()<=256,"E_BUDGET");return x.EnumerateArray().ToArray();}
    static double[] Vector(JsonElement x){var a=Arr(x);Need(a.Length==3,"E_SCHEMA");return a.Select(Number).ToArray();}
    static BigInteger Ticks(JsonElement x){
        Obj(x,"seconds nanos epoch scale");var s=S(x,"seconds");Need(Regex.IsMatch(s,"^(0|-?[1-9][0-9]*)$",RegexOptions.CultureInvariant),"E_CANONICAL_INTEGER");Need(long.TryParse(s,NumberStyles.AllowLeadingSign,CultureInfo.InvariantCulture,out var sec),"E_OVERFLOW");Need(P(x,"nanos").TryGetUInt32(out var ns)&&ns<1000000000,"E_RANGE");Need(S(x,"epoch")=="genesis-epoch"&&S(x,"scale")=="coordinate","E_TIME");return new BigInteger(sec)*1000000000+ns;
    }
    static (BigInteger,BigInteger) Interval(JsonElement x){Obj(x,"from until");var a=Ticks(P(x,"from"));var b=Ticks(P(x,"until"));Need(a<=b,"E_TIME");return(a,b);}
    static void Frame(JsonElement x){Obj(x,"id origin_m orientation dynamic");Id(S(x,"id"));Vector(P(x,"origin_m"));Need(S(x,"orientation")=="right-handed-inertial"&&!P(x,"dynamic").GetBoolean(),"E_FRAME");}
    static void ContextShape(JsonElement c){Obj(c,"subject mode explicit excluded override_policy required time frame budget");Obj(P(c,"time"),"seconds nanos epoch scale");Obj(P(c,"budget"),"max_sources max_samples max_work");foreach(var k in new[]{"explicit","excluded","required"})Arr(P(c,k));}
    static void RequestShape(JsonElement q){Obj(q,"request_id base_revision model_id model_version operation context");ContextShape(P(q,"context"));}
    static void Shapes(JsonElement x){
        if(x.ValueKind==JsonValueKind.Object){
            if(x.TryGetProperty("request",out var c))ContextShape(c);
            if(x.TryGetProperty("type",out var tag)&&tag.ValueKind==JsonValueKind.String){if(tag.GetString()=="timestamp")Obj(P(x,"value"),"seconds nanos epoch scale");if(tag.GetString()=="request")RequestShape(P(x,"value"));}
            foreach(var p in x.EnumerateObject())Shapes(p.Value);
        }else if(x.ValueKind==JsonValueKind.Array)foreach(var v in Arr(x))Shapes(v);
    }
    static object World(JsonElement w){
        Obj(w,"universe_id world_id timeline_id revision time frame entities relationships model");foreach(var key in new[]{"universe_id","world_id","timeline_id","revision"})Id(S(w,key));Frame(P(w,"frame"));var time=Ticks(P(w,"time"));var ids=new HashSet<string>();var states=new HashSet<string>();double mass=0;var entities=Arr(P(w,"entities"));Need(entities.Length is >=1 and <=64,"E_BUDGET");
        foreach(var e in entities){
            Obj(e,"id kind state_id mass_kg kinematics geometry materials representation validity provenance");Id(S(e,"id"));Id(S(e,"kind"));Id(S(e,"state_id"));Need(ids.Add(S(e,"id"))&&states.Add(S(e,"state_id")),"E_DUPLICATE");var(a,b)=Interval(P(e,"validity"));Need(time>=a&&time<=b,"E_EXPIRED");
            var m=P(e,"mass_kg");if(m.ValueKind!=JsonValueKind.Null){var n=Number(m);Need(n>0,"E_RANGE");mass+=n;Need(double.IsFinite(mass),"E_FINITE");}
            var k=P(e,"kinematics");if(k.ValueKind!=JsonValueKind.Null){Obj(k,"position_m velocity_m_s frame time");Vector(P(k,"position_m"));Vector(P(k,"velocity_m_s"));Need(S(k,"frame")==S(P(w,"frame"),"id"),"E_FRAME");Need(Ticks(P(k,"time"))==time,"E_TIME");}
            var g=P(e,"geometry");if(g.ValueKind!=JsonValueKind.Null){Obj(g,"shape radius_m");Need(S(g,"shape")=="sphere"&&Number(P(g,"radius_m"))>0,"E_RANGE");}
            foreach(var mat in Arr(P(e,"materials"))){Obj(mat,"species mass_kg basis phase unknown_remainder");Id(S(mat,"species"));Need(S(mat,"basis")=="mass"&&new[]{"solid","liquid","gas","unknown"}.Contains(S(mat,"phase")),"E_UNIT");if(P(mat,"mass_kg").ValueKind==JsonValueKind.Null)Need(P(mat,"unknown_remainder").GetBoolean(),"E_UNKNOWN");else Need(Number(P(mat,"mass_kg"))>=0,"E_RANGE");}
            var r=P(e,"representation");switch(S(r,"type")){
                case "lumped":Obj(r,"type");break;
                case "layered":Obj(r,"type layer_ids");foreach(var n in Arr(P(r,"layer_ids")))Id(n.GetString()!);break;
                case "network":Obj(r,"type node_ids");foreach(var n in Arr(P(r,"node_ids")))Id(n.GetString()!);break;
                case "spatial_field":Obj(r,"type unit values coverage");Need(S(r,"unit")=="K","E_UNIT");foreach(var v in Arr(P(r,"values")))Need(Number(v)>=0,"E_RANGE");break;
                case "population":Obj(r,"type count hypothetical");Need(P(r,"hypothetical").GetBoolean(),"E_UNSUPPORTED");break;
                default:throw new InvalidDataException("E_SCHEMA");
            }
        }
        foreach(var r in Arr(P(w,"relationships"))){Obj(r,"from to relation");Need(ids.Contains(S(r,"from"))&&ids.Contains(S(r,"to")),"E_MISSING");Need(S(r,"from")!=S(r,"to")&&new[]{"component_of","orbits","depends_on"}.Contains(S(r,"relation")),"E_RELATION");}
        var model=P(w,"model");Obj(model,"id version assumptions regime fidelity units frame error_budget provenance available");Id(S(model,"id"));Arr(P(model,"assumptions"));Need(S(model,"version")=="1"&&S(model,"units")=="SI"&&S(model,"frame")==S(P(w,"frame"),"id")&&!P(model,"available").GetBoolean()&&Number(P(model,"error_budget"))>=0,"E_MODEL");
        return new{entities=ids.Count,sum_of_declared_mass_entries_kg=mass,revision=S(w,"revision")};
    }
    static object Read(JsonElement f){
        Obj(f,"schema_version fixture_id evidence provenance payload");Need(P(f,"schema_version").GetInt32()==1,"E_VERSION");Id(S(f,"fixture_id"));Need(new[]{"synthetic-fixture","analytical-reference","boundary-fixture"}.Contains(S(f,"evidence")),"E_EVIDENCE");var p=P(f,"payload");Obj(p,"kind data");var d=P(p,"data");object semantics;
        switch(S(p,"kind")){
            case "world":semantics=World(d);break;
            case "time":Obj(d,"base plus_ns plus_ms expected_ns expected_ms invalid_seconds");var b=Ticks(P(d,"base"));var ns=Ticks(P(d,"plus_ns"))-b;var ms=Ticks(P(d,"plus_ms"))-b;Need(ns.ToString(CultureInfo.InvariantCulture)==S(d,"expected_ns")&&ms.ToString(CultureInfo.InvariantCulture)==S(d,"expected_ms"),"E_TIME");Arr(P(d,"invalid_seconds"));semantics=new{delta_ns=ns.ToString(CultureInfo.InvariantCulture),delta_ms=ms.ToString(CultureInfo.InvariantCulture),base_ticks=b.ToString(CultureInfo.InvariantCulture)};break;
            case "frames":Obj(d,"frames point_m from to expected_m camera_m expected_relative_m");foreach(var fr in Arr(P(d,"frames")))Frame(fr);var pt=Vector(P(d,"point_m"));var origin=Vector(P(d,"camera_m"));Vector(P(d,"expected_m"));Vector(P(d,"expected_relative_m"));semantics=new{relative_m=pt.Zip(origin,(a,c)=>a-c).ToArray()};break;
            case "trajectory":Obj(d,"trajectories acceleration");var counts=new List<int>();foreach(var t in Arr(P(d,"trajectories"))){Obj(t,"id frame base_revision validity mu_m3_s2 semi_major_m eccentricity samples");var(lo,hi)=Interval(P(t,"validity"));BigInteger? prev=null;var samples=Arr(P(t,"samples"));Need(samples.Length>=2,"E_MISSING");foreach(var sample in samples){Obj(sample,"time position_m velocity_m_s");var n=Ticks(P(sample,"time"));Need(n>=lo&&n<=hi&&(prev==null||n>prev),"E_TIME");prev=n;Vector(P(sample,"position_m"));Vector(P(sample,"velocity_m_s"));}counts.Add(samples.Length);}var acc=P(d,"acceleration");Obj(acc,"mass_kg distance_m g_m3_kg_s2 expected_m_s2 abs_tolerance rel_tolerance");foreach(var prop in acc.EnumerateObject())Number(prop.Value);semantics=new{sample_counts=counts};break;
            case "context":Obj(d,"world fields cases");World(P(d,"world"));foreach(var field in Arr(P(d,"fields"))){Obj(field,"id source_id acceleration_m_s2 frame validity coverage");Id(S(field,"id"));Interval(P(field,"validity"));if(P(field,"acceleration_m_s2").ValueKind!=JsonValueKind.Null)Vector(P(field,"acceleration_m_s2"));}foreach(var c in Arr(P(d,"cases"))){Obj(c,"id request expected_sources expected_error");Id(S(c,"id"));Arr(P(c,"expected_sources"));}semantics=new{cases=P(d,"cases").GetArrayLength()};break;
            case "trials":Obj(d,"cases");foreach(var c in Arr(P(d,"cases"))){Id(S(c,"id"));Obj(c,S(c,"type") switch{"quantity"=>"type id value unit semantic expected_error","compare"=>"type id actual reference unit reference_unit abs rel expected_match expected_error","timestamp"=>"type id value expected_error","request"=>"type id value expected_error",_=>throw new InvalidDataException("E_SCHEMA")});}semantics=new{cases=P(d,"cases").GetArrayLength()};break;
            case "transfer":Obj(d,"base_revision proposals");Id(S(d,"base_revision"));foreach(var t in Arr(P(d,"proposals"))){Obj(t,"id from to species unit before after amount expected_error");Id(S(t,"id"));foreach(var n in Arr(P(t,"before")).Concat(Arr(P(t,"after"))))Number(n);Number(P(t,"amount"));}semantics=new{cases=P(d,"proposals").GetArrayLength()};break;
            default:throw new InvalidDataException("E_SCHEMA");
        }
        return new{status="VALID",fixture_id=S(f,"fixture_id"),semantics};
    }
    public static int Main(string[] args){try{Need(args.Length==1,"E_ARGUMENT");using var stream=File.OpenRead(args[0]);Need(stream.Length<=1048576,"E_BUDGET");using var doc=JsonDocument.Parse(stream,new JsonDocumentOptions{MaxDepth=64});Shapes(doc.RootElement);Console.WriteLine(JsonSerializer.Serialize(Read(doc.RootElement)));return 0;}catch(Exception e)when(e is InvalidDataException or JsonException or InvalidOperationException or FormatException or KeyNotFoundException or OverflowException){Console.WriteLine(JsonSerializer.Serialize(new{status="REJECTED",error=e.Message}));return 1;}}
}
