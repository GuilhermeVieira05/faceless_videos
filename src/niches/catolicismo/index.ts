import {coreScenes} from '../../core/ScriptVideo';
import type {NicheDefinition, Script} from '../../core/types';
import defaultScript from '../../../content/catolicismo/001-exemplo.json';
import {catolicismoTheme} from './theme';

export const catolicismo: NicheDefinition = {
	id: 'catolicismo',
	label: 'Catolicismo',
	theme: catolicismoTheme,
	scenes: coreScenes,
	// cena de mídia sempre com legenda da narração
	captionTypes: ['media'],
	defaultScript: defaultScript as Script,
};
