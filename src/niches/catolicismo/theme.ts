import type {Theme} from '../../core/types';

/** Cores litúrgicas: roxo (Advento/Quaresma) como base, ouro como destaque, vermelho (mártires/Pentecostes) como apoio. */
export const catolicismoTheme: Theme = {
	id: 'catolicismo',
	handle: '@cronicasdafeserie',
	align: 'center',
	bg: ['#1A0F2E', '#3B1B5C', '#2A1245'],
	glow: ['#E8C46A', '#B3202A'],
	pattern: 'none',
	text: '#FBF6E9',
	muted: '#D9CBE8',
	accent: '#E8C46A',
	accent2: '#C8323C',
	surface: 'rgba(251,246,233,0.08)',
	surfaceBorder: 'rgba(232,196,106,0.35)',
	good: '#7FD6A0',
	bad: '#E5737B',
	fontSans: 'Inter, system-ui, sans-serif',
	fontMono: '"DejaVu Sans Mono", ui-monospace, Menlo, Consolas, monospace',
};
