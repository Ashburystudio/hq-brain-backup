import React from 'react';
import {CalculateMetadataFunction, Composition} from 'remotion';
import {PowerMap, PowerMapProps} from './PowerMap';
import {QuoteCard, QuoteCardProps, TextCard, TextCardProps} from './Cards';
import {ShortFrame, ShortFrameProps} from './ShortFrame';
import {Layered, LayeredProps} from './Layered';
import {Frame} from './shared';

// Every composition takes its size, fps and length from its props, so one template serves 16:9 and 9:16.
const fromProps: CalculateMetadataFunction<Frame> = ({props}) => ({
  durationInFrames: Math.max(1, Math.ceil(props.duration * props.fps)),
  fps: props.fps,
  width: props.width,
  height: props.height,
});

const frame169: Frame = {duration: 4, fps: 24, width: 1920, height: 1080};

const sampleMap: PowerMapProps = {
  ...frame169,
  state: 'state-02',
  map: {
    nodes: [
      {id: 'P01', label: 'Porsche SE', type: 'company', x: 0.3, y: 0.45},
      {id: 'P02', label: 'Volkswagen', type: 'company', x: 0.7, y: 0.45},
      {id: 'P03', label: 'Porsche & Piëch families', type: 'family', x: 0.3, y: 0.17},
      {id: 'P04', label: 'Short sellers', type: 'fund', x: 0.7, y: 0.8},
    ],
    states: [
      {id: 'state-01', caption: 'Early 2008', show: ['P01', 'P02', 'P03'], edges: [{from: 'P03', to: 'P01', type: 'control', label: 'family control'}]},
      {
        id: 'state-02',
        caption: 'October 2008',
        show: ['P01', 'P02', 'P03', 'P04'],
        edges: [
          {from: 'P03', to: 'P01', type: 'control', label: 'family control'},
          {from: 'P01', to: 'P02', type: 'ownership', label: '42.6%'},
          {from: 'P04', to: 'P02', type: 'money', label: 'short'},
        ],
        highlight: ['P01'],
      },
    ],
  },
};

export const Root: React.FC = () => (
  <>
    <Composition id="PowerMap" component={PowerMap as React.FC<any>} durationInFrames={96} fps={24} width={1920} height={1080} defaultProps={sampleMap} calculateMetadata={fromProps as any} />
    <Composition
      id="TextCard"
      component={TextCard as React.FC<any>}
      durationInFrames={72}
      fps={24}
      width={1920}
      height={1080}
      defaultProps={{...frame169, duration: 3, text: '€30 billion in two days', kicker: 'October 2008'} as TextCardProps}
      calculateMetadata={fromProps as any}
    />
    <Composition
      id="QuoteCard"
      component={QuoteCard as React.FC<any>}
      durationInFrames={120}
      fps={24}
      width={1920}
      height={1080}
      defaultProps={{...frame169, duration: 5, quote: 'Sample quote text for preview only.', speaker: 'Speaker name', source: 'Publisher, date'} as QuoteCardProps}
      calculateMetadata={fromProps as any}
    />
    <Composition
      id="Layered"
      component={Layered as React.FC<any>}
      durationInFrames={120}
      fps={24}
      width={1920}
      height={1080}
      defaultProps={{...frame169, duration: 5, layers: [], camera: 'push-in', fx: ['dust']} as LayeredProps}
      calculateMetadata={fromProps as any}
    />
    <Composition
      id="ShortFrame"
      component={ShortFrame as React.FC<any>}
      durationInFrames={120}
      fps={30}
      width={1080}
      height={1920}
      defaultProps={{duration: 4, fps: 30, width: 1080, height: 1920, segments: [], words: []} as ShortFrameProps}
      calculateMetadata={fromProps as any}
    />
  </>
);
