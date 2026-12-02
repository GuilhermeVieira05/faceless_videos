import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile} from 'remotion';
import {Background, ProgressBar} from './Background';
import {Captions, WordCaptions} from './Captions';
import {SceneFade} from './SceneFade';
import {Bullets} from './scenes/Bullets';
import {MediaScene} from './scenes/MediaScene';
import {Hook} from './scenes/Hook';
import {Outro} from './scenes/Outro';
import type {NicheDefinition, SceneComponent, VideoProps} from './types';

/** Abertura: com `src` vira cena de imagem (título no card do topo); sem `src` é o Hook de texto. */
const HookOrMedia: SceneComponent = (props) =>
	props.scene.src ? (
		<MediaScene {...props} scene={{...props.scene, tela: props.scene.tela ?? String(props.scene.title ?? '').replace(/\*/g, '')}} />
	) : (
		<Hook {...props} />
	);

/** Cenas que qualquer nicho pode usar sem escrever código. */
export const coreScenes: Record<string, SceneComponent> = {
	hook: HookOrMedia,
	bullets: Bullets,
	outro: Outro,
	media: MediaScene,
};

/** Transforma a definição de um nicho em um componente de vídeo que renderiza o roteiro JSON. */
export const createNicheComponent = (niche: NicheDefinition): React.FC<VideoProps> => {
	const NicheVideo: React.FC<VideoProps> = ({script, resolved}) => {
		if (!resolved) return null;
		const handle = script.handle ?? niche.theme.handle;
		// modo vídeo curto: legenda palavra a palavra no centro e corte seco (sem fade)
		const shorts = (script as any).legenda === 'palavra' || script.scenes.some((s) => s.tela !== undefined);

		return (
			<AbsoluteFill style={{fontFamily: niche.theme.fontSans}}>
				<Background theme={niche.theme} />
				{script.scenes.map((scene, i) => {
					const info = resolved[i];
					const Scene = niche.scenes[scene.type];
					if (!Scene) throw new Error(`Cena desconhecida "${scene.type}" no nicho "${niche.id}"`);
					const hasImage = scene.type === 'media' || (scene.type === 'hook' && Boolean(scene.src));
					// no modo curto, a legenda central só entra nas cenas de imagem; o resto já tem texto na tela
					const hasCaptions = Boolean(scene.narration) && (shorts ? false : (scene.captions ?? niche.captionTypes.includes(scene.type)));
					const wordCaptions = shorts && Boolean(scene.narration) && hasImage;
					const Wrap: React.FC<{children: React.ReactNode}> = ({children}) =>
						shorts ? <AbsoluteFill>{children}</AbsoluteFill> : <SceneFade frames={info.frames}>{children}</SceneFade>;

					return (
						<Sequence key={i} from={info.startFrame} durationInFrames={info.frames}>
							<Wrap>
								<Scene scene={scene} theme={niche.theme} frames={info.frames} hasCaptions={hasCaptions} handle={handle} shorts={shorts} />
								{hasCaptions && scene.narration ? (
									<Captions text={scene.narration} speechFrames={info.speechFrames} theme={niche.theme} />
								) : null}
								{wordCaptions ? (
									<WordCaptions text={scene.narration as string} speechFrames={info.speechFrames} theme={niche.theme} highlight={scene.destaque} />
								) : null}
							</Wrap>
							{info.audio ? <Audio src={staticFile(info.audio)} /> : null}
						</Sequence>
					);
				})}
				<ProgressBar theme={niche.theme} />
			</AbsoluteFill>
		);
	};
	return NicheVideo;
};
