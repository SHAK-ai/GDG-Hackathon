import { useFrame } from "@react-three/fiber";
import { useRef } from "react";
import * as THREE from "three";
export function Classroom() { const ref = useRef<THREE.Mesh>(null); useFrame((_, delta) => { if (ref.current) ref.current.rotation.y += delta * 0.2; }); return <><ambientLight intensity={1.5}/><directionalLight position={[3,4,2]} intensity={2}/><mesh ref={ref} position={[0,0,0]}><sphereGeometry args={[1,32,32]}/><meshStandardMaterial color="#60a5fa"/></mesh><mesh position={[0,-1.2,0]}><boxGeometry args={[5,.2,3]}/><meshStandardMaterial color="#374151"/></mesh></>; }
