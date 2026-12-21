import React from 'react';
import {AbsoluteFill, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

const NAVY = '#14213D', OR = '#FF6B2C', F = 'Helvetica, Arial, sans-serif';

const Pop: React.FC<{children: React.ReactNode; delay?: number; style?: React.CSSProperties}> = ({children, delay = 0, style}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f - delay, fps, config: {damping: 12}});
  return <div style={{transform: `scale(${s})`, opacity: s, ...style}}>{children}</div>;
};

const Bg: React.FC<{src: string; zoom?: [number, number]; pos?: string}> = ({src, zoom = [1.0, 1.12]}) => {
  const f = useCurrentFrame(); const {durationInFrames} = useVideoConfig();
  const z = interpolate(f, [0, durationInFrames], zoom);
  return (
    <AbsoluteFill>
      <Img src={staticFile(src)} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(40px) brightness(0.7)', transform: 'scale(1.2)'}} />
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center'}}>
        <Img src={staticFile(src)} style={{width: 1080 * 1.25, transform: `scale(${z})`, borderRadius: 0, boxShadow: '0 30px 80px rgba(0,0,0,.45)'}} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Shade: React.FC = () => <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(20,33,61,0.55) 0%, rgba(20,33,61,0) 40%, rgba(20,33,61,0) 55%, rgba(20,33,61,0.85) 100%)'}} />;

const Hook: React.FC = () => (
  <AbsoluteFill>
    <Bg src="before.jpg" pos="73% 50%" />
    <Shade />
    <AbsoluteFill style={{justifyContent: 'flex-start', alignItems: 'center', paddingTop: 260}}>
      <Pop><div style={{fontFamily: F, fontWeight: 900, fontSize: 96, color: '#fff', textAlign: 'center', lineHeight: 1.05, textShadow: '0 6px 24px rgba(0,0,0,.5)', padding: '0 60px'}}>Beras sama-sama<br />1 kg...</div></Pop>
      <Pop delay={18}><div style={{marginTop: 30, fontFamily: F, fontWeight: 900, fontSize: 104, color: '#fff', background: OR, padding: '10px 40px', borderRadius: 24}}>kok beda rasa?</div></Pop>
    </AbsoluteFill>
  </AbsoluteFill>
);

const Points: React.FC = () => {
  const items = ['Digiling sehari sebelum kirim', 'Tanpa pemutih & pewangi', 'Langsung dari petani'];
  return (
    <AbsoluteFill>
      <Bg src="after.jpg" zoom={[1.15, 1.0]} pos="30% 50%" />
      <Shade />
      <AbsoluteFill style={{justifyContent: 'flex-end', padding: '0 70px 220px'}}>
        {items.map((t, i) => (
          <Pop key={t} delay={i * 22} style={{marginTop: 28}}>
            <div style={{display: 'flex', alignItems: 'center', background: 'rgba(255,255,255,0.95)', borderRadius: 30, padding: '30px 36px', boxShadow: '0 10px 30px rgba(0,0,0,.25)'}}>
              <div style={{width: 78, height: 78, borderRadius: 39, background: i % 2 ? NAVY : OR, color: '#fff', fontFamily: F, fontWeight: 900, fontSize: 44, display: 'flex', alignItems: 'center', justifyContent: 'center', marginRight: 30, flexShrink: 0}}>{i + 1}</div>
              <div style={{fontFamily: F, fontWeight: 900, fontSize: 54, color: NAVY, lineHeight: 1.1}}>{t}</div>
            </div>
          </Pop>
        ))}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Cta: React.FC = () => {
  const f = useCurrentFrame();
  const pulse = 1 + 0.04 * Math.sin(f / 4);
  return (
    <AbsoluteFill style={{background: `linear-gradient(160deg, #162542 0%, #22596B 100%)`, justifyContent: 'center', alignItems: 'center'}}>
      <Pop><div style={{fontFamily: F, fontWeight: 900, fontSize: 70, color: '#fff', textAlign: 'center', lineHeight: 1.15, padding: '0 80px'}}>Coba 1 kg dulu,<br />rasain bedanya</div></Pop>
      <Pop delay={14}><div style={{marginTop: 50, fontFamily: F, fontWeight: 900, fontSize: 130, color: OR}}>Rp18.000</div></Pop>
      <Pop delay={26}><div style={{transform: `scale(${pulse})`, marginTop: 60, fontFamily: F, fontWeight: 900, fontSize: 64, color: NAVY, background: '#fff', borderRadius: 60, padding: '28px 64px'}}>Chat WA di bio</div></Pop>
      <div style={{position: 'absolute', bottom: 90, fontFamily: 'Arial', fontSize: 34, color: 'rgba(255,255,255,0.7)'}}>Contoh video · dibuat dengan Claude + Remotion</div>
    </AbsoluteFill>
  );
};

export const Promo: React.FC = () => (
  <AbsoluteFill style={{background: NAVY}}>
    <Sequence durationInFrames={120}><Hook /></Sequence>
    <Sequence from={120} durationInFrames={210}><Points /></Sequence>
    <Sequence from={330} durationInFrames={120}><Cta /></Sequence>
  </AbsoluteFill>
);
