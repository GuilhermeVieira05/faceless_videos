import React, {useState} from 'react';
import {AbsoluteFill, Img, interpolate, OffthreadVideo, staticFile, useCurrentFrame} from 'remotion';
import {Character, POSES, type Pose, type Side} from '../Character';
import {spring, useVideoConfig} from 'remotion';
import {alpha, CAPTION_H, HEIGHT, SAFE, WIDTH} from '../layout';
import {Rich} from '../rich';
import type {SceneProps} from '../types';

type Motion = 'zoom-in' | 'zoom-out' | 'pan-left' | 'pan-right' | 'pan-up' | 'parallax';

/**
 * Imagem ou clipe em tela cheia com movimento, legenda e narração (a legenda vem do campo `narration`).
 * Fundo: se `src` faltar ou o arquivo não carregar, cai num gradiente do tema.
 * Campo opcional `character: {pose, lado}` (pose: apontando|bravo|surpreso|pensando|comemorando|cintura; lado: esquerda|direita).
 * Campos: `src` (arquivo em public/, ex.: "media/catolicismo/foto.jpg"), `kind?` ("image" | "video", por padrão pela extensão),
 * `motion?` ("zoom-in" | "zoom-out" | "pan-left" | "pan-right" | "pan-up" | "parallax"), `label?` (texto curto no topo).
 */
export const MediaScene: React.FC<SceneProps> = ({scene, theme, frames, shorts = false}) => {
	const frame = useCurrentFrame();
	const [failed, setFailed] = useState(false);
	const hasSrc = Boolean(scene.src) && !failed;
	const src = hasSrc ? staticFile(String(scene.src)) : '';
	const isVideo = (scene.kind ?? (/\.(mp4|mov|webm|m4v)$/i.test(String(scene.src ?? '')) ? 'video' : 'image')) === 'video';
	const ch = scene.character as {pose?: string; lado?: Side; img?: string} | undefined;
	const {fps} = useVideoConfig();
	const pop = spring({frame, fps, config: {damping: 14, stiffness: 120}});
	const bob = Math.sin(frame / 11) * 8;
	const pose: Pose = POSES.includes(ch?.pose as Pose) ? (ch?.pose as Pose) : 'apontando';
	const motion = (scene.motion ?? 'zoom-in') as Motion;
	const t = interpolate(frame, [0, Math.max(1, frames)], [0, 1], {extrapolateRight: 'clamp'});

	const fill: React.CSSProperties = {width: WIDTH, height: HEIGHT, objectFit: 'cover'};
	const Media = ({style}: {style?: React.CSSProperties}) =>
		isVideo ? <OffthreadVideo src={src} muted onError={() => setFailed(true)} style={{...fill, ...style}} /> : <Img src={src} maxRetries={0} onError={() => setFailed(true)} style={{...fill, ...style}} />;

	// tela dividida: a imagem já vem dividida; só mostramos os rótulos nas duas metades
	const tela = scene.tela ? String(scene.tela) : '';
	const split = shorts && /ANTES/i.test(tela) && /DEPOIS/i.test(tela);
	const splitLabel = (word: string) => (tela.match(new RegExp(`${word}\\s*:?\\s*([^·|]*)`, 'i'))?.[1] ?? '').trim();

	let main: React.CSSProperties = {};
	if (shorts) {
		// Ken Burns lento: 1.00 -> 1.12 (ou o inverso), pan bem leve
		const k = motion === 'zoom-out' ? 1.12 - 0.12 * t : 1 + 0.12 * t;
		const dx = motion === 'pan-right' ? (t - 0.5) * 6 : motion === 'pan-left' ? (0.5 - t) * 6 : 0;
		main = {transform: `scale(${motion.startsWith('pan') ? 1.1 : k}) translateX(${dx}%)`};
	} else
	switch (motion) {
		case 'zoom-out':
			main = {transform: `scale(${1.25 - 0.2 * t})`};
			break;
		case 'pan-left':
			main = {transform: `scale(1.2) translateX(${(0.5 - t) * 8}%)`};
			break;
		case 'pan-right':
			main = {transform: `scale(1.2) translateX(${(t - 0.5) * 8}%)`};
			break;
		case 'pan-up':
			main = {transform: `scale(1.2) translateY(${(0.5 - t) * 8}%)`};
			break;
		case 'parallax':
			main = {transform: `scale(${1.12 + 0.06 * t}) translateX(${(0.5 - t) * 5}%)`};
			break;
		default:
			main = {transform: `scale(${1.05 + 0.2 * t})`};
	}

	return (
		<AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
			{!hasSrc ? (
				<AbsoluteFill style={{background: `radial-gradient(circle at 50% 38%, ${theme.bg[1]} 0%, ${theme.bg[0]} 75%)`, transform: main.transform, transformOrigin: 'center'}} />
			) : null}
			{hasSrc && motion === 'parallax' ? (
				// fundo desfocado se move devagar e em sentido oposto ao primeiro plano: dá a sensação de profundidade
				<AbsoluteFill style={{transform: `scale(1.35) translateX(${(t - 0.5) * 6}%)`, filter: 'blur(28px) brightness(0.7)'}}>
					<Media />
				</AbsoluteFill>
			) : null}
			{hasSrc ? (
				<AbsoluteFill style={{...main, transformOrigin: 'center'}}>
					<Media style={motion === 'parallax' ? {objectFit: 'contain'} : undefined} />
				</AbsoluteFill>
			) : null}
			{/* escurece topo e base para o texto e a legenda ficarem legíveis */}
			<AbsoluteFill
				style={{
					background: `linear-gradient(180deg, ${alpha('#1A0F2E', 0.65)} 0%, transparent 25%, transparent 50%, ${alpha('#1A0F2E', 0.85)} 100%)`,
				}}
			/>
			{shorts ? null : ch?.img ? (
				<Img
					src={staticFile(ch.img)}
					style={{
						position: 'absolute',
						bottom: SAFE.bottom + CAPTION_H - 10 + bob,
						[ch.lado === 'esquerda' ? 'left' : 'right']: 20,
						height: 560,
						transform: `scale(${pop}) ${ch.lado === 'esquerda' ? 'scaleX(-1)' : ''}`,
						transformOrigin: 'bottom center',
						filter: 'drop-shadow(0 10px 18px rgba(0,0,0,0.55))',
					}}
				/>
			) : ch ? (
				<Character pose={pose} side={ch.lado} bottom={SAFE.bottom + CAPTION_H} />
			) : null}
			{shorts && tela && !split ? (
				<div style={{position: 'absolute', top: 210, left: 0, right: 0, display: 'flex', justifyContent: 'center', padding: '0 60px', opacity: interpolate(frame, [0, 8], [0, 1], {extrapolateRight: 'clamp'})}}>
					<div style={{textAlign: 'center', fontWeight: 900, fontSize: 78, lineHeight: 1.08, letterSpacing: -1, textTransform: 'uppercase', WebkitTextStroke: '14px #000', paintOrder: 'stroke fill', textShadow: '0 8px 24px rgba(0,0,0,0.6)'}}>
						{(() => {
							// *trecho* = destaque na cor do tema; "A: B" quebra a linha depois dos dois pontos
							const dest = (t: string, base: string) =>
								t.split('*').map((part, i) => (
									<span key={i} style={{color: i % 2 === 1 ? theme.accent : base}}>{part}</span>
								));
							const limpo = tela;
							const idx = limpo.indexOf(':');
							if (idx > 0 && !limpo.slice(0, idx).includes('*')) {
								return (
									<>
										<span style={{color: theme.accent}}>{limpo.slice(0, idx)}:</span>
										<br />
										{dest(limpo.slice(idx + 1).trim(), '#fff')}
									</>
								);
							}
							if (idx > 0) {
								return (
									<>
										{dest(limpo.slice(0, idx + 1), '#fff')}
										<br />
										{dest(limpo.slice(idx + 1).trim(), '#fff')}
									</>
								);
							}
							return dest(limpo, '#fff');
						})()}
					</div>
				</div>
			) : null}
			{split ? (
				<>
					<div style={{position: 'absolute', top: 210, left: 0, width: WIDTH / 2, display: 'flex', justifyContent: 'center'}}>
						<div style={{padding: '18px 34px', borderRadius: 28, background: theme.good, color: '#06210F', fontWeight: 900, fontSize: 56, textAlign: 'center'}}>ANTES{splitLabel('ANTES') ? <div style={{fontSize: 34}}>{splitLabel('ANTES')}</div> : null}</div>
					</div>
					<div style={{position: 'absolute', top: 210, right: 0, width: WIDTH / 2, display: 'flex', justifyContent: 'center'}}>
						<div style={{padding: '18px 34px', borderRadius: 28, background: theme.bad, color: '#2A0610', fontWeight: 900, fontSize: 56, textAlign: 'center'}}>DEPOIS{splitLabel('DEPOIS') ? <div style={{fontSize: 34}}>{splitLabel('DEPOIS')}</div> : null}</div>
					</div>
				</>
			) : null}
			{scene.label && !shorts ? (
				<div
					style={{
						position: 'absolute',
						top: SAFE.top,
						left: SAFE.left,
						right: SAFE.right,
						textAlign: 'center',
						color: theme.accent,
						fontWeight: 800,
						fontSize: 44,
						letterSpacing: 5,
						textTransform: 'uppercase',
						textShadow: '0 2px 18px rgba(0,0,0,0.7)',
					}}
				>
					<Rich text={String(scene.label)} color={theme.text} />
				</div>
			) : null}
		</AbsoluteFill>
	);
};
