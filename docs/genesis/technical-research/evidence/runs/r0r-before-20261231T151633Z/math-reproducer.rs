use genesis_foundation::{math::*,time::ScientificTime,contracts::{TransferProposal,transfer}};
fn main(){
 let mut bad=ScientificTime::new(0,0).unwrap();bad.nanos=1_000_000_000;
 let p=Position{coordinates:Vec3::new([1.,2.,3.]).unwrap(),frame:"root".into(),time:bad.clone()};
 let d=Displacement{vector:Vec3::new([0.;3]).unwrap(),frame:"root".into(),time:bad};
 let invalid_time_accepted=p.displaced(&d).is_ok();
 let bad_dimension_accepted=Dimension([17,0,0,0,0,0,0]).combine(Dimension([-17,0,0,0,0,0,0]),false).is_ok();
 let t=TransferProposal{id:"overdraft".into(),from:"ocean".into(),to:"atmosphere".into(),species:"water".into(),unit:"kg".into(),before:[0.,1.],after:[0.,1.],amount:1e-13,expected_error:None};
 println!("{{\"invalid_equal_time_accepted\":{},\"invalid_dimensions_cancelled_to_valid\":{},\"positive_transfer_from_empty_source_accepted\":{}}}",invalid_time_accepted,bad_dimension_accepted,transfer(&t).is_ok());
}
