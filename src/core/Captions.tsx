import React from 'react';
import {spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {CAPTION_H, SAFE} from './layout';
import type {Theme} from './types';

type TimedWord = {word: string; start: number; end: number};

const START_OFFSET = 4;

/** Distribui as palavras ao longo da fala, proporcional ao tamanho de cada uma. */
const timeWords = (text: string, speechFrames: number): TimedWord[] => {
	const words = text.split(/\s+/).filter(Boolean);
	if (words.length === 0) return [];
	const weights = words.map((w) => w.length + 2);
	const total = weights.reduce((a, b) => a + b, 0);
	const usable = Math.max(speechFrames - START_OFFSET, words.length * 3);
	let cursor = START_OFFSET;
	return words.map((word, i) => {
		const dur = (usable * weights[i]) / total;
		const item = {word, start: cursor, end: cursor + dur};
		cursor += dur;
		return item;
	});
};

/** Agrupa em blocos curtos (até 4 palavras / 24 letras), quebrando depois de pontuação. */
const chunkWords = (words: TimedWord[]): TimedWord[][] => {
	const chunks: TimedWord[][] = [];
	let current: TimedWord[] = [];
	let chars = 0;
	for (const w of words) {
		if (current.length > 0 && (current.length >= 4 || chars + w.word.length > 24)) {
			chunks.push(current);
			current = [];
			chars = 0;
		}
		current.push(w);
		chars += w.word.length + 1;
		if (/[.,!?;:]$/.test(w.word)) {
			chunks.push(current);
			current = [];
			chars = 0;
		}
	}
	if (current.length > 0) chunks.push(current);
	return chunks;
};

export const Captions: React.FC<{text: string; speechFrames: number; theme: Theme}> = ({text, speechFrames, theme}) => {
	const frame = useCurrentFrame();
	const {fps} = useVideoConfig();

	const chunks = React.useMemo(() => chunkWords(timeWords(text, speechFrames)), [text, speechFrames]);

	let index = -1;
	for (let i = 0; i < chunks.length; i++) if (frame >= chunks[i][0].start) index = i;
	if (index < 0) return null;

	const chunk = chunks[index];
	const lastEnd = chunks[chunks.length - 1].slice(-1)[0].end;
	if (frame > lastEnd + 12) return null;

	const pop = spring({frame: frame - chunk[0].start, fps, config: {damping: 16, stiffness: 280}, durationInFrames: 10});

	return (
		<div
			style={{
				position: 'absolute',
				left: SAFE.left,
				right: SAFE.right,
				bottom: SAFE.bottom,
				height: CAPTION_H,
				display: 'flex',
				alignItems: 'center',
				justifyContent: 'center',
				textAlign: 'center',
			}}
		>
			<div
				style={{
					transform: `scale(${0.88 + 0.12 * pop})`,
					fontFamily: theme.fontSans,
					fontWeight: 900,
					fontSize: 78,
					lineHeight: 1.12,
					letterSpacing: -1,
					WebkitTextStroke: '14px rgba(0,0,0,0.92)',
					paintOrder: 'stroke fill',
					textShadow: '0 8px 24px rgba(0,0,0,0.45)',
				}}
			>
				{chunk.map((w, i) => {
					const active = frame >= w.start && frame < w.end;
					return (
						<span key={i} style={{color: active ? theme.accent : '#FFFFFF', marginRight: i < chunk.length - 1 ? 18 : 0}}>
							{w.word}
						</span>
					);
				})}
			</div>
		</div>
	);
};

/** Agrupa em blocos de 1 a 3 palavras (até 20 letras), quebrando depois de pontuação. */
const chunkShort = (words: TimedWord[]): TimedWord[][] => {
	const chunks: TimedWord[][] = [];
	let current: TimedWord[] = [];
	let chars = 0;
	for (const w of words) {
		if (current.length > 0 && (current.length >= 3 || chars + w.word.length > 20)) {
			chunks.push(current);
			current = [];
			chars = 0;
		}
		current.push(w);
		chars += w.word.length + 1;
		if (/[.,!?;:]$/.test(w.word)) {
			chunks.push(current);
			current = [];
			chars = 0;
		}
	}
	if (current.length > 0) chunks.push(current);
	return chunks;
};

const norm = (w: string) =>
	w
		.toLowerCase()
		.normalize('NFD')
		.replace(/[\u0300-\u036f]/g, '')
		.replace(/[^a-z0-9]/g, '');

/**
 * Legenda de vídeo curto: 1 a 3 palavras por vez, no centro da tela, branca com contorno preto grosso.
 * As palavras são distribuídas ao longo da fala (`speechFrames` = duração do áudio da cena).
 * `highlight`: palavras-chave (campo `destaque` da cena) pintadas com a cor de destaque do tema.
 */
export const WordCaptions: React.FC<{text: string; speechFrames: number; theme: Theme; highlight?: string[]}> = ({text, speechFrames, theme, highlight = []}) => {
	const frame = useCurrentFrame();
	const {fps} = useVideoConfig();
	const chunks = React.useMemo(() => chunkShort(timeWords(text, speechFrames)), [text, speechFrames]);
	const keys = React.useMemo(() => highlight.map(norm).filter(Boolean), [highlight]);

	let index = -1;
	for (let i = 0; i < chunks.length; i++) if (frame >= chunks[i][0].start) index = i;
	if (index < 0) return null;
	const chunk = chunks[index];
	const lastEnd = chunks[chunks.length - 1].slice(-1)[0].end;
	if (frame > lastEnd + 6) return null;
	const pop = spring({frame: frame - chunk[0].start, fps, config: {damping: 14, stiffness: 320}, durationInFrames: 8});

	return (
		<div style={{position: 'absolute', left: SAFE.left, right: SAFE.right, top: '87%', transform: 'translateY(-50%)', display: 'flex', justifyContent: 'center', textAlign: 'center'}}>
			<div
				style={{
					transform: `scale(${0.85 + 0.15 * pop})`,
					fontFamily: theme.fontSans,
					fontWeight: 900,
					fontSize: 96,
					lineHeight: 1.1,
					letterSpacing: -1,
					textTransform: 'uppercase',
					WebkitTextStroke: '22px #000',
					paintOrder: 'stroke fill',
					textShadow: '0 10px 28px rgba(0,0,0,0.5)',
				}}
			>
				{chunk.map((w, i) => (
					<span key={i} style={{color: keys.includes(norm(w.word)) ? theme.accent : '#FFFFFF', marginRight: i < chunk.length - 1 ? 22 : 0, display: 'inline-block'}}>
						{w.word}
					</span>
				))}
			</div>
		</div>
	);
};
