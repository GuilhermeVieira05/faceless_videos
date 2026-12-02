import React from 'react';
import {interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';

export type Pose = 'apontando' | 'bravo' | 'surpreso' | 'pensando' | 'comemorando' | 'cintura';
export const POSES: Pose[] = ['apontando', 'bravo', 'surpreso', 'pensando', 'comemorando', 'cintura'];
export type Side = 'esquerda' | 'direita';

// Mascote da marca Bug de Produção: joaninha (casco vermelho, cabeça escura, pernas em forma de colchetes).
const SHELL_A = '#FB7185';
const SHELL_B = '#E11D48';
const HEAD = '#0E1630';
const LINE = '#F4F7FF';
const LEG = '#38BDF8';
const ANT = '#A78BFA';
const SPOT = '#0B1026';

type P = [number, number];
const path = (pts: P[]) => 'M' + pts.map((p) => p.join(' ')).join(' L');
const Leg: React.FC<{pts: P[]}> = ({pts}) => (
	<path d={path(pts)} fill="none" stroke={LEG} strokeWidth={26} strokeLinecap="round" strokeLinejoin="round" />
);
const mirror = (pts: P[]): P[] => pts.map(([x, y]) => [440 - x, y]);

// Pernas padrão (lado esquerdo do desenho): 3 traços, como colchetes de código.
const L_UP: P[] = [[84, 270], [34, 236]];
const L_MID: P[] = [[72, 335], [12, 335]];
const L_LOW: P[] = [[86, 400], [34, 452]];

const legsFor = (pose: Pose): {left: P[][]; right: P[][]} => {
	const base = {left: [L_UP, L_MID, L_LOW], right: [mirror(L_UP), mirror(L_MID), mirror(L_LOW)]};
	switch (pose) {
		case 'surpreso': // pernas para cima
			return {
				left: [[[88, 262], [40, 190], [48, 130]], [[74, 322], [14, 250], [20, 196]], L_LOW],
				right: [mirror([[88, 262], [40, 190], [48, 130]]), mirror([[74, 322], [14, 250], [20, 196]]), mirror(L_LOW)],
			};
		case 'comemorando':
			return {
				left: [[[90, 262], [44, 170], [70, 100]], [[74, 322], [14, 240], [30, 170]], L_LOW],
				right: [mirror([[90, 262], [44, 170], [70, 100]]), mirror([[74, 322], [14, 240], [30, 170]]), mirror(L_LOW)],
			};
		case 'apontando': // perna da frente estendida para o lado do centro da tela (esquerda do desenho)
			return {left: [[[84, 262], [20, 215], [-40, 175]], L_MID, L_LOW], right: base.right};
		case 'pensando': // uma perna no "queixo"
			return {left: base.left, right: [mirror(L_UP), mirror(L_MID), mirror(L_LOW)]};
		case 'bravo':
			return {left: [[[84, 270], [40, 300], [70, 330]], L_MID, L_LOW], right: [[[356, 270], [400, 300], [370, 330]], mirror(L_MID), mirror(L_LOW)]};
		case 'cintura':
			return {left: [[[84, 262], [28, 300], [84, 352]], L_MID, L_LOW], right: [[[356, 262], [412, 300], [356, 352]], mirror(L_MID), mirror(L_LOW)]};
		default:
			return base;
	}
};

const Eye: React.FC<{cx: number; blink: number; r?: number; look?: P; shape?: 'open' | 'happy'}> = ({cx, blink, r = 26, look = [0, 0], shape = 'open'}) => {
	if (shape === 'happy') return <path d={`M${cx - r} 134 Q${cx} ${134 - r * 1.1} ${cx + r} 134`} fill="none" stroke={LINE} strokeWidth={9} strokeLinecap="round" />;
	return (
		<g transform={`translate(${cx} 128) scale(1 ${Math.max(0.08, 1 - blink)})`}>
			<ellipse rx={r} ry={r * 1.12} fill="#fff" />
			<circle cx={look[0]} cy={look[1]} r={r * 0.58} fill="#0B1026" />
			<circle cx={look[0] - r * 0.2} cy={look[1] - r * 0.22} r={r * 0.22} fill="#fff" />
			<circle cx={look[0] + r * 0.18} cy={look[1] + r * 0.2} r={r * 0.1} fill="#fff" />
		</g>
	);
};

const Face: React.FC<{pose: Pose; blink: number}> = ({pose, blink}) => {
	const mouth = (d: string, fill = 'none') => <path d={d} fill={fill} stroke={LINE} strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" />;
	const brow = (x1: number, y1: number, x2: number, y2: number) => <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={LINE} strokeWidth={9} strokeLinecap="round" />;
	switch (pose) {
		case 'surpreso':
			return (
				<g>
					<Eye cx={176} blink={blink} r={32} /><Eye cx={264} blink={blink} r={32} />
					{brow(150, 78, 190, 72)}{brow(250, 72, 290, 78)}
					<ellipse cx={220} cy={174} rx={13} ry={17} fill="#0B1026" stroke={LINE} strokeWidth={6} />
				</g>
			);
		case 'bravo':
			return (
				<g>
					<Eye cx={178} blink={blink} look={[3, 3]} /><Eye cx={262} blink={blink} look={[-3, 3]} />
					{brow(146, 82, 198, 104)}{brow(294, 82, 242, 104)}
					{mouth('M196 178 Q220 156 244 178')}
				</g>
			);
		case 'pensando':
			return (
				<g>
					<Eye cx={178} blink={blink} look={[6, -9]} /><Eye cx={262} blink={blink} look={[6, -9]} />
					{brow(152, 100, 198, 96)}{brow(246, 84, 292, 94)}
					{mouth('M204 172 Q222 166 240 176')}
				</g>
			);
		case 'comemorando':
			return (
				<g>
					<Eye cx={178} blink={blink} shape="happy" /><Eye cx={262} blink={blink} shape="happy" />
					<path d="M184 156 Q220 212 256 156 Z" fill="#fff" />
					<path d="M200 178 Q220 190 240 178" fill="#FB7185" />
				</g>
			);
		case 'apontando':
			return (
				<g>
					<Eye cx={178} blink={blink} look={[-6, 0]} /><Eye cx={262} blink={blink} look={[-6, 0]} />
					{mouth('M194 164 Q220 192 246 164')}
				</g>
			);
		default:
			return (
				<g>
					<Eye cx={178} blink={blink} /><Eye cx={262} blink={blink} />
					{mouth('M202 166 Q220 180 238 166')}
				</g>
			);
	}
};

const Antennae: React.FC<{pose: Pose}> = ({pose}) => (
	<g stroke={ANT} strokeWidth={14} strokeLinecap="round" fill="none">
		<path d="M190 72 Q160 20 118 12" />
		<circle cx={114} cy={12} r={14} fill={ANT} stroke="none" />
		{pose === 'pensando' ? (
			<g>
				<path d="M250 72 Q262 36 290 30 Q326 24 322 -4 Q318 -32 286 -32" />
				<circle cx={286} cy={12} r={9} fill={ANT} stroke="none" />
			</g>
		) : (
			<g><path d="M250 72 Q280 20 322 12" /><circle cx={326} cy={12} r={14} fill={ANT} stroke="none" /></g>
		)}
	</g>
);

const Confetti: React.FC = () => (
	<g>
		{[[50, 70, '#E8C46A'], [380, 60, '#A78BFA'], [20, 20, '#34D399'], [415, 130, '#38BDF8'], [130, 0, '#FB7185'], [320, 0, '#E8C46A']].map(([x, y, c], i) => (
			<rect key={i} x={x as number} y={y as number} width={14} height={14} rx={3} fill={c as string} transform={`rotate(${i * 37} ${x} ${y})`} />
		))}
	</g>
);

/** Joaninha mascote (SVG, fundo transparente, viewBox 440x560). `blink` 0..1 fecha os olhos. */
export const CharacterSvg: React.FC<{pose: Pose; blink?: number}> = ({pose, blink = 0}) => {
	const legs = legsFor(pose);
	const lean = pose === 'bravo' ? -8 : 0;
	return (
		<svg viewBox="-60 -50 560 640" width="100%" height="100%" style={{overflow: 'visible'}}>
			<defs>
				<linearGradient id="shell" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor={SHELL_A} /><stop offset="1" stopColor={SHELL_B} /></linearGradient>
			</defs>
			<g transform={`rotate(${lean} 220 540)`}>
				{[...legs.left, ...legs.right].map((l, i) => <Leg key={i} pts={l} />)}
				<Antennae pose={pose} />
				{/* casco */}
				<ellipse cx={220} cy={350} rx={150} ry={170} fill="url(#shell)" stroke={LINE} strokeWidth={10} />
				<line x1={220} y1={190} x2={220} y2={518} stroke={LINE} strokeWidth={8} opacity={0.85} />
				{[[160, 320, 28], [280, 320, 28], [168, 420, 22], [272, 420, 22]].map(([x, y, r], i) => <circle key={i} cx={x} cy={y} r={r} fill={SPOT} opacity={0.88} />)}
				<ellipse cx={170} cy={262} rx={30} ry={14} fill="#fff" opacity={0.22} transform="rotate(-25 170 262)" />
				{/* cabeça */}
				<ellipse cx={220} cy={130} rx={112} ry={80} fill={HEAD} stroke={LINE} strokeWidth={10} />
				<Face pose={pose} blink={blink} />
				{pose === 'pensando' ? <Leg pts={[[350, 300], [326, 232], [262, 196]]} /> : null}
				{pose === 'comemorando' ? <Confetti /> : null}
			</g>
		</svg>
	);
};

type Props = {pose: Pose; side?: Side; bottom: number; size?: number; delay?: number};

/** Entra de baixo (spring), balança de leve e pisca; espelha conforme o lado. */
export const Character: React.FC<Props> = ({pose, side = 'direita', bottom, size = 320, delay = 6}) => {
	const frame = useCurrentFrame();
	const {fps} = useVideoConfig();
	const enter = spring({frame: frame - delay, fps, config: {damping: 13, stiffness: 120}});
	const sway = Math.sin(frame / 9) * 3;
	const bob = Math.sin(frame / 7) * 6;
	const rise = interpolate(enter, [0, 1], [size * 1.6, 0]);
	const phase = (frame + 20) % 100; // pisca a cada ~3,3 s
	const blink = phase < 6 ? 1 - Math.abs(phase - 3) / 3 : 0;
	const left = side === 'esquerda';
	return (
		<div
			style={{
				position: 'absolute',
				bottom,
				[left ? 'left' : 'right']: 36,
				width: size,
				height: size * (640 / 560),
				transform: `translateY(${rise + bob}px) rotate(${sway}deg) scaleX(${left ? -1 : 1})`,
				transformOrigin: '50% 100%',
				filter: 'drop-shadow(0 12px 24px rgba(0,0,0,0.55))',
			}}
		>
			<CharacterSvg pose={pose} blink={blink} />
		</div>
	);
};
