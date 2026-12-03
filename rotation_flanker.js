/************************* 
 * Rotation_Flanker *
 *************************/

import { core, data, sound, util, visual, hardware } from './lib/psychojs-2026.2.4.js';
const { PsychoJS } = core;
const { TrialHandler, MultiStairHandler } = data;
const { Scheduler } = util;
//some handy aliases as in the psychopy scripts;
const { abs, sin, cos, PI: pi, sqrt } = Math;
const { round } = util;


// store info about the experiment session:
let expName = 'rotation_flanker';  // from the Builder filename that created this script
let expInfo = {
    'participant': '',
};
let PILOTING = util.getUrlParameters().has('__pilotToken');

// Start code blocks for 'Before Experiment'
// init psychoJS:
const psychoJS = new PsychoJS({
  debug: true
});

// open window:
psychoJS.openWindow({
  fullscr: true,
  color: new util.Color([0,0,0]),
  units: 'height',
  waitBlanking: true,
  backgroundImage: '',
  backgroundFit: 'none',
});
// schedule the experiment:
psychoJS.schedule(psychoJS.gui.DlgFromDict({
  dictionary: expInfo,
  title: expName
}));

const flowScheduler = new Scheduler(psychoJS);
const dialogCancelScheduler = new Scheduler(psychoJS);
psychoJS.scheduleCondition(function() { return (psychoJS.gui.dialogComponent.button === 'OK'); },flowScheduler, dialogCancelScheduler);

// flowScheduler gets run if the participants presses OK
flowScheduler.add(updateInfo); // add timeStamp
flowScheduler.add(experimentInit);
flowScheduler.add(rotation_instrRoutineBegin());
flowScheduler.add(rotation_instrRoutineEachFrame());
flowScheduler.add(rotation_instrRoutineEnd());
const trials_training_rotationLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(trials_training_rotationLoopBegin(trials_training_rotationLoopScheduler));
flowScheduler.add(trials_training_rotationLoopScheduler);
flowScheduler.add(trials_training_rotationLoopEnd);




flowScheduler.add(main_rotation_instrRoutineBegin());
flowScheduler.add(main_rotation_instrRoutineEachFrame());
flowScheduler.add(main_rotation_instrRoutineEnd());
const trials_main_rotationLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(trials_main_rotationLoopBegin(trials_main_rotationLoopScheduler));
flowScheduler.add(trials_main_rotationLoopScheduler);
flowScheduler.add(trials_main_rotationLoopEnd);



flowScheduler.add(instr_flankerRoutineBegin());
flowScheduler.add(instr_flankerRoutineEachFrame());
flowScheduler.add(instr_flankerRoutineEnd());
const trialsLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(trialsLoopBegin(trialsLoopScheduler));
flowScheduler.add(trialsLoopScheduler);
flowScheduler.add(trialsLoopEnd);




flowScheduler.add(instr_flanker_mainRoutineBegin());
flowScheduler.add(instr_flanker_mainRoutineEachFrame());
flowScheduler.add(instr_flanker_mainRoutineEnd());
const trials_2LoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(trials_2LoopBegin(trials_2LoopScheduler));
flowScheduler.add(trials_2LoopScheduler);
flowScheduler.add(trials_2LoopEnd);



flowScheduler.add(saveRoutineBegin());
flowScheduler.add(saveRoutineEachFrame());
flowScheduler.add(saveRoutineEnd());
flowScheduler.add(quitPsychoJS, 'Thank you for your patience.', true);

// quit if user presses Cancel in dialog box:
dialogCancelScheduler.add(quitPsychoJS, 'Thank you for your patience.', false);

psychoJS.start({
  expName: expName,
  expInfo: expInfo,
  resources: [
    // resources:
    {'name': 'train_stimuli.csv', 'path': 'train_stimuli.csv'},
    {'name': 'mr_stimuli/1_0.jpg', 'path': 'mr_stimuli/1_0.jpg'},
    {'name': 'mr_stimuli/1_0_R.jpg', 'path': 'mr_stimuli/1_0_R.jpg'},
    {'name': 'mr_stimuli/1_50.jpg', 'path': 'mr_stimuli/1_50.jpg'},
    {'name': 'mr_stimuli/1_50_R.jpg', 'path': 'mr_stimuli/1_50_R.jpg'},
    {'name': 'mr_stimuli/1_100.jpg', 'path': 'mr_stimuli/1_100.jpg'},
    {'name': 'mr_stimuli/1_100_R.jpg', 'path': 'mr_stimuli/1_100_R.jpg'},
    {'name': 'mr_stimuli/1_150.jpg', 'path': 'mr_stimuli/1_150.jpg'},
    {'name': 'mr_stimuli/1_150_R.jpg', 'path': 'mr_stimuli/1_150_R.jpg'},
    {'name': 'main_stimuli.csv', 'path': 'main_stimuli.csv'},
    {'name': 'mr_stimuli/2_0.jpg', 'path': 'mr_stimuli/2_0.jpg'},
    {'name': 'mr_stimuli/2_0_R.jpg', 'path': 'mr_stimuli/2_0_R.jpg'},
    {'name': 'mr_stimuli/2_50.jpg', 'path': 'mr_stimuli/2_50.jpg'},
    {'name': 'mr_stimuli/2_50_R.jpg', 'path': 'mr_stimuli/2_50_R.jpg'},
    {'name': 'mr_stimuli/2_100.jpg', 'path': 'mr_stimuli/2_100.jpg'},
    {'name': 'mr_stimuli/2_100_R.jpg', 'path': 'mr_stimuli/2_100_R.jpg'},
    {'name': 'mr_stimuli/2_150.jpg', 'path': 'mr_stimuli/2_150.jpg'},
    {'name': 'mr_stimuli/2_150_R.jpg', 'path': 'mr_stimuli/2_150_R.jpg'},
    {'name': 'mr_stimuli/3_0.jpg', 'path': 'mr_stimuli/3_0.jpg'},
    {'name': 'mr_stimuli/3_0_R.jpg', 'path': 'mr_stimuli/3_0_R.jpg'},
    {'name': 'mr_stimuli/3_50.jpg', 'path': 'mr_stimuli/3_50.jpg'},
    {'name': 'mr_stimuli/3_50_R.jpg', 'path': 'mr_stimuli/3_50_R.jpg'},
    {'name': 'mr_stimuli/3_100.jpg', 'path': 'mr_stimuli/3_100.jpg'},
    {'name': 'mr_stimuli/3_100_R.jpg', 'path': 'mr_stimuli/3_100_R.jpg'},
    {'name': 'mr_stimuli/3_150.jpg', 'path': 'mr_stimuli/3_150.jpg'},
    {'name': 'mr_stimuli/3_150_R.jpg', 'path': 'mr_stimuli/3_150_R.jpg'},
    {'name': 'mr_stimuli/4_0.jpg', 'path': 'mr_stimuli/4_0.jpg'},
    {'name': 'mr_stimuli/4_0_R.jpg', 'path': 'mr_stimuli/4_0_R.jpg'},
    {'name': 'mr_stimuli/4_50.jpg', 'path': 'mr_stimuli/4_50.jpg'},
    {'name': 'mr_stimuli/4_50_R.jpg', 'path': 'mr_stimuli/4_50_R.jpg'},
    {'name': 'mr_stimuli/4_100.jpg', 'path': 'mr_stimuli/4_100.jpg'},
    {'name': 'mr_stimuli/4_100_R.jpg', 'path': 'mr_stimuli/4_100_R.jpg'},
    {'name': 'mr_stimuli/4_150.jpg', 'path': 'mr_stimuli/4_150.jpg'},
    {'name': 'mr_stimuli/4_150_R.jpg', 'path': 'mr_stimuli/4_150_R.jpg'},
    {'name': 'mr_stimuli/5_0.jpg', 'path': 'mr_stimuli/5_0.jpg'},
    {'name': 'mr_stimuli/5_0_R.jpg', 'path': 'mr_stimuli/5_0_R.jpg'},
    {'name': 'mr_stimuli/5_50.jpg', 'path': 'mr_stimuli/5_50.jpg'},
    {'name': 'mr_stimuli/5_50_R.jpg', 'path': 'mr_stimuli/5_50_R.jpg'},
    {'name': 'mr_stimuli/5_100.jpg', 'path': 'mr_stimuli/5_100.jpg'},
    {'name': 'mr_stimuli/5_100_R.jpg', 'path': 'mr_stimuli/5_100_R.jpg'},
    {'name': 'mr_stimuli/5_150.jpg', 'path': 'mr_stimuli/5_150.jpg'},
    {'name': 'mr_stimuli/5_150_R.jpg', 'path': 'mr_stimuli/5_150_R.jpg'},
    {'name': 'mr_stimuli/6_0.jpg', 'path': 'mr_stimuli/6_0.jpg'},
    {'name': 'mr_stimuli/6_0_R.jpg', 'path': 'mr_stimuli/6_0_R.jpg'},
    {'name': 'mr_stimuli/6_50.jpg', 'path': 'mr_stimuli/6_50.jpg'},
    {'name': 'mr_stimuli/6_50_R.jpg', 'path': 'mr_stimuli/6_50_R.jpg'},
    {'name': 'mr_stimuli/6_100.jpg', 'path': 'mr_stimuli/6_100.jpg'},
    {'name': 'mr_stimuli/6_100_R.jpg', 'path': 'mr_stimuli/6_100_R.jpg'},
    {'name': 'mr_stimuli/6_150.jpg', 'path': 'mr_stimuli/6_150.jpg'},
    {'name': 'mr_stimuli/6_150_R.jpg', 'path': 'mr_stimuli/6_150_R.jpg'},
    {'name': 'mr_stimuli/7_0.jpg', 'path': 'mr_stimuli/7_0.jpg'},
    {'name': 'mr_stimuli/7_0_R.jpg', 'path': 'mr_stimuli/7_0_R.jpg'},
    {'name': 'mr_stimuli/7_50.jpg', 'path': 'mr_stimuli/7_50.jpg'},
    {'name': 'mr_stimuli/7_50_R.jpg', 'path': 'mr_stimuli/7_50_R.jpg'},
    {'name': 'mr_stimuli/7_100.jpg', 'path': 'mr_stimuli/7_100.jpg'},
    {'name': 'mr_stimuli/7_100_R.jpg', 'path': 'mr_stimuli/7_100_R.jpg'},
    {'name': 'mr_stimuli/7_150.jpg', 'path': 'mr_stimuli/7_150.jpg'},
    {'name': 'mr_stimuli/7_150_R.jpg', 'path': 'mr_stimuli/7_150_R.jpg'},
    {'name': 'mr_stimuli/8_0.jpg', 'path': 'mr_stimuli/8_0.jpg'},
    {'name': 'mr_stimuli/8_0_R.jpg', 'path': 'mr_stimuli/8_0_R.jpg'},
    {'name': 'mr_stimuli/8_50.jpg', 'path': 'mr_stimuli/8_50.jpg'},
    {'name': 'mr_stimuli/8_50_R.jpg', 'path': 'mr_stimuli/8_50_R.jpg'},
    {'name': 'mr_stimuli/8_100.jpg', 'path': 'mr_stimuli/8_100.jpg'},
    {'name': 'mr_stimuli/8_100_R.jpg', 'path': 'mr_stimuli/8_100_R.jpg'},
    {'name': 'mr_stimuli/8_150.jpg', 'path': 'mr_stimuli/8_150.jpg'},
    {'name': 'mr_stimuli/8_150_R.jpg', 'path': 'mr_stimuli/8_150_R.jpg'},
    {'name': 'mr_stimuli/9_0.jpg', 'path': 'mr_stimuli/9_0.jpg'},
    {'name': 'mr_stimuli/9_0_R.jpg', 'path': 'mr_stimuli/9_0_R.jpg'},
    {'name': 'mr_stimuli/9_50.jpg', 'path': 'mr_stimuli/9_50.jpg'},
    {'name': 'mr_stimuli/9_50_R.jpg', 'path': 'mr_stimuli/9_50_R.jpg'},
    {'name': 'mr_stimuli/9_100.jpg', 'path': 'mr_stimuli/9_100.jpg'},
    {'name': 'mr_stimuli/9_100_R.jpg', 'path': 'mr_stimuli/9_100_R.jpg'},
    {'name': 'mr_stimuli/9_150.jpg', 'path': 'mr_stimuli/9_150.jpg'},
    {'name': 'mr_stimuli/9_150_R.jpg', 'path': 'mr_stimuli/9_150_R.jpg'},
    {'name': 'mr_stimuli/10_0.jpg', 'path': 'mr_stimuli/10_0.jpg'},
    {'name': 'mr_stimuli/10_0_R.jpg', 'path': 'mr_stimuli/10_0_R.jpg'},
    {'name': 'mr_stimuli/10_50.jpg', 'path': 'mr_stimuli/10_50.jpg'},
    {'name': 'mr_stimuli/10_50_R.jpg', 'path': 'mr_stimuli/10_50_R.jpg'},
    {'name': 'mr_stimuli/10_100.jpg', 'path': 'mr_stimuli/10_100.jpg'},
    {'name': 'mr_stimuli/10_100_R.jpg', 'path': 'mr_stimuli/10_100_R.jpg'},
    {'name': 'mr_stimuli/10_150.jpg', 'path': 'mr_stimuli/10_150.jpg'},
    {'name': 'mr_stimuli/10_150_R.jpg', 'path': 'mr_stimuli/10_150_R.jpg'},
    {'name': 'mr_stimuli/11_0.jpg', 'path': 'mr_stimuli/11_0.jpg'},
    {'name': 'mr_stimuli/11_0_R.jpg', 'path': 'mr_stimuli/11_0_R.jpg'},
    {'name': 'mr_stimuli/11_50.jpg', 'path': 'mr_stimuli/11_50.jpg'},
    {'name': 'mr_stimuli/11_50_R.jpg', 'path': 'mr_stimuli/11_50_R.jpg'},
    {'name': 'mr_stimuli/11_100.jpg', 'path': 'mr_stimuli/11_100.jpg'},
    {'name': 'mr_stimuli/11_100_R.jpg', 'path': 'mr_stimuli/11_100_R.jpg'},
    {'name': 'mr_stimuli/11_150.jpg', 'path': 'mr_stimuli/11_150.jpg'},
    {'name': 'mr_stimuli/11_150_R.jpg', 'path': 'mr_stimuli/11_150_R.jpg'},
    {'name': 'mr_stimuli/12_0.jpg', 'path': 'mr_stimuli/12_0.jpg'},
    {'name': 'mr_stimuli/12_0_R.jpg', 'path': 'mr_stimuli/12_0_R.jpg'},
    {'name': 'mr_stimuli/12_50.jpg', 'path': 'mr_stimuli/12_50.jpg'},
    {'name': 'mr_stimuli/12_50_R.jpg', 'path': 'mr_stimuli/12_50_R.jpg'},
    {'name': 'mr_stimuli/12_100.jpg', 'path': 'mr_stimuli/12_100.jpg'},
    {'name': 'mr_stimuli/12_100_R.jpg', 'path': 'mr_stimuli/12_100_R.jpg'},
    {'name': 'mr_stimuli/12_150.jpg', 'path': 'mr_stimuli/12_150.jpg'},
    {'name': 'mr_stimuli/12_150_R.jpg', 'path': 'mr_stimuli/12_150_R.jpg'},
    {'name': 'mr_stimuli/13_0.jpg', 'path': 'mr_stimuli/13_0.jpg'},
    {'name': 'mr_stimuli/13_0_R.jpg', 'path': 'mr_stimuli/13_0_R.jpg'},
    {'name': 'mr_stimuli/13_50.jpg', 'path': 'mr_stimuli/13_50.jpg'},
    {'name': 'mr_stimuli/13_50_R.jpg', 'path': 'mr_stimuli/13_50_R.jpg'},
    {'name': 'mr_stimuli/13_100.jpg', 'path': 'mr_stimuli/13_100.jpg'},
    {'name': 'mr_stimuli/13_100_R.jpg', 'path': 'mr_stimuli/13_100_R.jpg'},
    {'name': 'mr_stimuli/13_150.jpg', 'path': 'mr_stimuli/13_150.jpg'},
    {'name': 'mr_stimuli/13_150_R.jpg', 'path': 'mr_stimuli/13_150_R.jpg'},
    {'name': 'flanker.csv', 'path': 'flanker.csv'},
    {'name': 'flanker.csv', 'path': 'flanker.csv'},
    {'name': 'default.png', 'path': 'https://pavlovia.org/assets/default/default.png'},
    {'name': 'train_stimuli.csv', 'path': 'train_stimuli.csv'},
    {'name': 'main_stimuli.csv', 'path': 'main_stimuli.csv'},
    {'name': 'flanker.csv', 'path': 'flanker.csv'},
    {'name': 'mr_stimuli/1_0.jpg', 'path': 'mr_stimuli/1_0.jpg'},
    {'name': 'mr_stimuli/1_0_R.jpg', 'path': 'mr_stimuli/1_0_R.jpg'},
    {'name': 'mr_stimuli/1_50.jpg', 'path': 'mr_stimuli/1_50.jpg'},
    {'name': 'mr_stimuli/1_50_R.jpg', 'path': 'mr_stimuli/1_50_R.jpg'},
    {'name': 'mr_stimuli/1_100.jpg', 'path': 'mr_stimuli/1_100.jpg'},
    {'name': 'mr_stimuli/1_100_R.jpg', 'path': 'mr_stimuli/1_100_R.jpg'},
    {'name': 'mr_stimuli/1_150.jpg', 'path': 'mr_stimuli/1_150.jpg'},
    {'name': 'mr_stimuli/1_150_R.jpg', 'path': 'mr_stimuli/1_150_R.jpg'},
    {'name': 'mr_stimuli/2_0.jpg', 'path': 'mr_stimuli/2_0.jpg'},
    {'name': 'mr_stimuli/2_0_R.jpg', 'path': 'mr_stimuli/2_0_R.jpg'},
    {'name': 'mr_stimuli/2_50.jpg', 'path': 'mr_stimuli/2_50.jpg'},
    {'name': 'mr_stimuli/2_50_R.jpg', 'path': 'mr_stimuli/2_50_R.jpg'},
    {'name': 'mr_stimuli/2_100.jpg', 'path': 'mr_stimuli/2_100.jpg'},
    {'name': 'mr_stimuli/2_100_R.jpg', 'path': 'mr_stimuli/2_100_R.jpg'},
    {'name': 'mr_stimuli/2_150.jpg', 'path': 'mr_stimuli/2_150.jpg'},
    {'name': 'mr_stimuli/2_150_R.jpg', 'path': 'mr_stimuli/2_150_R.jpg'},
    {'name': 'mr_stimuli/3_0.jpg', 'path': 'mr_stimuli/3_0.jpg'},
    {'name': 'mr_stimuli/3_0_R.jpg', 'path': 'mr_stimuli/3_0_R.jpg'},
    {'name': 'mr_stimuli/3_50.jpg', 'path': 'mr_stimuli/3_50.jpg'},
    {'name': 'mr_stimuli/3_50_R.jpg', 'path': 'mr_stimuli/3_50_R.jpg'},
    {'name': 'mr_stimuli/3_100.jpg', 'path': 'mr_stimuli/3_100.jpg'},
    {'name': 'mr_stimuli/3_100_R.jpg', 'path': 'mr_stimuli/3_100_R.jpg'},
    {'name': 'mr_stimuli/3_150.jpg', 'path': 'mr_stimuli/3_150.jpg'},
    {'name': 'mr_stimuli/3_150_R.jpg', 'path': 'mr_stimuli/3_150_R.jpg'},
    {'name': 'mr_stimuli/4_0.jpg', 'path': 'mr_stimuli/4_0.jpg'},
    {'name': 'mr_stimuli/4_0_R.jpg', 'path': 'mr_stimuli/4_0_R.jpg'},
    {'name': 'mr_stimuli/4_50.jpg', 'path': 'mr_stimuli/4_50.jpg'},
    {'name': 'mr_stimuli/4_50_R.jpg', 'path': 'mr_stimuli/4_50_R.jpg'},
    {'name': 'mr_stimuli/4_100.jpg', 'path': 'mr_stimuli/4_100.jpg'},
    {'name': 'mr_stimuli/4_100_R.jpg', 'path': 'mr_stimuli/4_100_R.jpg'},
    {'name': 'mr_stimuli/4_150.jpg', 'path': 'mr_stimuli/4_150.jpg'},
    {'name': 'mr_stimuli/4_150_R.jpg', 'path': 'mr_stimuli/4_150_R.jpg'},
    {'name': 'mr_stimuli/5_0.jpg', 'path': 'mr_stimuli/5_0.jpg'},
    {'name': 'mr_stimuli/5_0_R.jpg', 'path': 'mr_stimuli/5_0_R.jpg'},
    {'name': 'mr_stimuli/5_50.jpg', 'path': 'mr_stimuli/5_50.jpg'},
    {'name': 'mr_stimuli/5_50_R.jpg', 'path': 'mr_stimuli/5_50_R.jpg'},
    {'name': 'mr_stimuli/5_100.jpg', 'path': 'mr_stimuli/5_100.jpg'},
    {'name': 'mr_stimuli/5_100_R.jpg', 'path': 'mr_stimuli/5_100_R.jpg'},
    {'name': 'mr_stimuli/5_150.jpg', 'path': 'mr_stimuli/5_150.jpg'},
    {'name': 'mr_stimuli/5_150_R.jpg', 'path': 'mr_stimuli/5_150_R.jpg'},
    {'name': 'mr_stimuli/6_0.jpg', 'path': 'mr_stimuli/6_0.jpg'},
    {'name': 'mr_stimuli/6_0_R.jpg', 'path': 'mr_stimuli/6_0_R.jpg'},
    {'name': 'mr_stimuli/6_50.jpg', 'path': 'mr_stimuli/6_50.jpg'},
    {'name': 'mr_stimuli/6_50_R.jpg', 'path': 'mr_stimuli/6_50_R.jpg'},
    {'name': 'mr_stimuli/6_100.jpg', 'path': 'mr_stimuli/6_100.jpg'},
    {'name': 'mr_stimuli/6_100_R.jpg', 'path': 'mr_stimuli/6_100_R.jpg'},
    {'name': 'mr_stimuli/6_150.jpg', 'path': 'mr_stimuli/6_150.jpg'},
    {'name': 'mr_stimuli/6_150_R.jpg', 'path': 'mr_stimuli/6_150_R.jpg'},
    {'name': 'mr_stimuli/7_0.jpg', 'path': 'mr_stimuli/7_0.jpg'},
    {'name': 'mr_stimuli/7_0_R.jpg', 'path': 'mr_stimuli/7_0_R.jpg'},
    {'name': 'mr_stimuli/7_50.jpg', 'path': 'mr_stimuli/7_50.jpg'},
    {'name': 'mr_stimuli/7_50_R.jpg', 'path': 'mr_stimuli/7_50_R.jpg'},
    {'name': 'mr_stimuli/7_100.jpg', 'path': 'mr_stimuli/7_100.jpg'},
    {'name': 'mr_stimuli/7_100_R.jpg', 'path': 'mr_stimuli/7_100_R.jpg'},
    {'name': 'mr_stimuli/7_150.jpg', 'path': 'mr_stimuli/7_150.jpg'},
    {'name': 'mr_stimuli/7_150_R.jpg', 'path': 'mr_stimuli/7_150_R.jpg'},
    {'name': 'mr_stimuli/8_0.jpg', 'path': 'mr_stimuli/8_0.jpg'},
    {'name': 'mr_stimuli/8_0_R.jpg', 'path': 'mr_stimuli/8_0_R.jpg'},
    {'name': 'mr_stimuli/8_50.jpg', 'path': 'mr_stimuli/8_50.jpg'},
    {'name': 'mr_stimuli/8_50_R.jpg', 'path': 'mr_stimuli/8_50_R.jpg'},
    {'name': 'mr_stimuli/8_100.jpg', 'path': 'mr_stimuli/8_100.jpg'},
    {'name': 'mr_stimuli/8_100_R.jpg', 'path': 'mr_stimuli/8_100_R.jpg'},
    {'name': 'mr_stimuli/8_150.jpg', 'path': 'mr_stimuli/8_150.jpg'},
    {'name': 'mr_stimuli/8_150_R.jpg', 'path': 'mr_stimuli/8_150_R.jpg'},
    {'name': 'mr_stimuli/9_0.jpg', 'path': 'mr_stimuli/9_0.jpg'},
    {'name': 'mr_stimuli/9_0_R.jpg', 'path': 'mr_stimuli/9_0_R.jpg'},
    {'name': 'mr_stimuli/9_50.jpg', 'path': 'mr_stimuli/9_50.jpg'},
    {'name': 'mr_stimuli/9_50_R.jpg', 'path': 'mr_stimuli/9_50_R.jpg'},
    {'name': 'mr_stimuli/9_100.jpg', 'path': 'mr_stimuli/9_100.jpg'},
    {'name': 'mr_stimuli/9_100_R.jpg', 'path': 'mr_stimuli/9_100_R.jpg'},
    {'name': 'mr_stimuli/9_150.jpg', 'path': 'mr_stimuli/9_150.jpg'},
    {'name': 'mr_stimuli/9_150_R.jpg', 'path': 'mr_stimuli/9_150_R.jpg'},
    {'name': 'mr_stimuli/10_0.jpg', 'path': 'mr_stimuli/10_0.jpg'},
    {'name': 'mr_stimuli/10_0_R.jpg', 'path': 'mr_stimuli/10_0_R.jpg'},
    {'name': 'mr_stimuli/10_50.jpg', 'path': 'mr_stimuli/10_50.jpg'},
    {'name': 'mr_stimuli/10_50_R.jpg', 'path': 'mr_stimuli/10_50_R.jpg'},
    {'name': 'mr_stimuli/10_100.jpg', 'path': 'mr_stimuli/10_100.jpg'},
    {'name': 'mr_stimuli/10_100_R.jpg', 'path': 'mr_stimuli/10_100_R.jpg'},
    {'name': 'mr_stimuli/10_150.jpg', 'path': 'mr_stimuli/10_150.jpg'},
    {'name': 'mr_stimuli/10_150_R.jpg', 'path': 'mr_stimuli/10_150_R.jpg'},
    {'name': 'mr_stimuli/11_0.jpg', 'path': 'mr_stimuli/11_0.jpg'},
    {'name': 'mr_stimuli/11_0_R.jpg', 'path': 'mr_stimuli/11_0_R.jpg'},
    {'name': 'mr_stimuli/11_50.jpg', 'path': 'mr_stimuli/11_50.jpg'},
    {'name': 'mr_stimuli/11_50_R.jpg', 'path': 'mr_stimuli/11_50_R.jpg'},
    {'name': 'mr_stimuli/11_100.jpg', 'path': 'mr_stimuli/11_100.jpg'},
    {'name': 'mr_stimuli/11_100_R.jpg', 'path': 'mr_stimuli/11_100_R.jpg'},
    {'name': 'mr_stimuli/11_150.jpg', 'path': 'mr_stimuli/11_150.jpg'},
    {'name': 'mr_stimuli/11_150_R.jpg', 'path': 'mr_stimuli/11_150_R.jpg'},
    {'name': 'mr_stimuli/12_0.jpg', 'path': 'mr_stimuli/12_0.jpg'},
    {'name': 'mr_stimuli/12_0_R.jpg', 'path': 'mr_stimuli/12_0_R.jpg'},
    {'name': 'mr_stimuli/12_50.jpg', 'path': 'mr_stimuli/12_50.jpg'},
    {'name': 'mr_stimuli/12_50_R.jpg', 'path': 'mr_stimuli/12_50_R.jpg'},
    {'name': 'mr_stimuli/12_100.jpg', 'path': 'mr_stimuli/12_100.jpg'},
    {'name': 'mr_stimuli/12_100_R.jpg', 'path': 'mr_stimuli/12_100_R.jpg'},
    {'name': 'mr_stimuli/12_150.jpg', 'path': 'mr_stimuli/12_150.jpg'},
    {'name': 'mr_stimuli/12_150_R.jpg', 'path': 'mr_stimuli/12_150_R.jpg'},
    {'name': 'mr_stimuli/13_0.jpg', 'path': 'mr_stimuli/13_0.jpg'},
    {'name': 'mr_stimuli/13_0_R.jpg', 'path': 'mr_stimuli/13_0_R.jpg'},
    {'name': 'mr_stimuli/13_50.jpg', 'path': 'mr_stimuli/13_50.jpg'},
    {'name': 'mr_stimuli/13_50_R.jpg', 'path': 'mr_stimuli/13_50_R.jpg'},
    {'name': 'mr_stimuli/13_100.jpg', 'path': 'mr_stimuli/13_100.jpg'},
    {'name': 'mr_stimuli/13_100_R.jpg', 'path': 'mr_stimuli/13_100_R.jpg'},
    {'name': 'mr_stimuli/13_150.jpg', 'path': 'mr_stimuli/13_150.jpg'},
    {'name': 'mr_stimuli/13_150_R.jpg', 'path': 'mr_stimuli/13_150_R.jpg'},
  ]
});

psychoJS.experimentLogger.setLevel(core.Logger.ServerLevel.INFO);


var currentLoop;
var frameDur;
async function updateInfo() {
  currentLoop = psychoJS.experiment;  // right now there are no loops
  expInfo['date'] = util.MonotonicClock.getDateStr();  // add a simple timestamp
  expInfo['expName'] = expName;
  expInfo['psychopyVersion'] = '2026.2.4';
  expInfo['OS'] = window.navigator.platform;


  // store frame rate of monitor if we can measure it successfully
  expInfo['frameRate'] = psychoJS.window.getActualFrameRate();
  if (typeof expInfo['frameRate'] !== 'undefined')
    frameDur = 1.0 / Math.round(expInfo['frameRate']);
  else
    frameDur = 1.0 / 60.0; // couldn't get a reliable measure so guess

  // add info from the URL:
  util.addInfoFromUrl(expInfo);
  

  
  psychoJS.experiment.dataFileName = (("." + "/") + ((((("data/" + expInfo["participant"]) + "_") + expName) + "_") + expInfo["date"]));
  psychoJS.experiment.field_separator = '\t';


  return Scheduler.Event.NEXT;
}


var rotation_instrClock;
var instruction_rotation;
var skip_instr_rotation;
var fixClock;
var fixation;
var training_rotationClock;
var train_stimuli_rotation;
var key_resp_training_rot;
var feedback_training_rotationClock;
var fb_train_rot;
var training_feedback_rot;
var main_rotation_instrClock;
var main_instr_rot;
var key_resp_instr_main_rotation;
var main_rotationClock;
var main_stimuli_rotation;
var key_resp_main_rot;
var instr_flankerClock;
var text_instr_flanker;
var key_resp_instr;
var train_flankerClock;
var flanker_training;
var key_resp_training_flanker;
var feedback_flankerClock;
var fb_train_flan;
var flanker_training_feedback;
var instr_flanker_mainClock;
var instr_flankr_main;
var key_resp_instr_main_flanker;
var saveClock;
var text;
var globalClock;
var routineTimer;
async function experimentInit() {
  // Initialize components for Routine "rotation_instr"
  rotation_instrClock = new util.Clock();
  instruction_rotation = new visual.TextStim({
    win: psychoJS.window,
    name: 'instruction_rotation',
    text: 'В этом задании вам будут показаны две объёмные фигуры, расположенные рядом. Они составлены из кубиков.\n\nИногда это одна и та же фигура, но одна из них повёрнута на некоторый угол. Иногда это зеркальные отражения друг друга: такие фигуры нельзя совместить, сколько их ни поворачивай (как левая и правая рука) .\n\nВаша задача: как можно быстрее и точнее определить, одна и та же это фигура или зеркальные отражения.\n\n\nВо время тренировочных проб вам будет показана обратная связь (верно / неверно)\n\n\nЕсли это одна и та же фигура, нажмите клавишу ВЛЕВО \n\n\nЕсли это зеркальные отражения, нажмите клавишу ВПРАВО\n\n\nНажмите на ПРОБЕЛ, чтобы начать тренировку',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.03,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  skip_instr_rotation = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "fix"
  fixClock = new util.Clock();
  fixation = new visual.TextStim({
    win: psychoJS.window,
    name: 'fixation',
    text: '+',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  // Initialize components for Routine "training_rotation"
  training_rotationClock = new util.Clock();
  train_stimuli_rotation = new visual.ImageStim({
    win : psychoJS.window,
    name : 'train_stimuli_rotation', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0], 
    draggable: false,
    size : [0.8, 0.5],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : 0.0 
  });
  key_resp_training_rot = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "feedback_training_rotation"
  feedback_training_rotationClock = new util.Clock();
  // Run 'Begin Experiment' code from code
  fb_train_rot = "";
  
  training_feedback_rot = new visual.TextStim({
    win: psychoJS.window,
    name: 'training_feedback_rot',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  // Initialize components for Routine "main_rotation_instr"
  main_rotation_instrClock = new util.Clock();
  main_instr_rot = new visual.TextStim({
    win: psychoJS.window,
    name: 'main_instr_rot',
    text: 'Тренировка закончена\n\nСейчас мы перейдем к основной части эксперимента. Обратной связи после проб здесь уже не будет\n\nНажмните ПРОБЕЛ, чтобы продолжить',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  key_resp_instr_main_rotation = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "main_rotation"
  main_rotationClock = new util.Clock();
  main_stimuli_rotation = new visual.ImageStim({
    win : psychoJS.window,
    name : 'main_stimuli_rotation', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0], 
    draggable: false,
    size : [0.8, 0.5],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : 0.0 
  });
  key_resp_main_rot = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "instr_flanker"
  instr_flankerClock = new util.Clock();
  text_instr_flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_instr_flanker',
    text: 'Отлично! С этим заданием закончили! Перейдем к последнему заданию\n\nВам будет показан ряд стрелок. Нажимайте левую клавишу, если центральная стрелка смотрит влево, и правую, если вправо. Остальные стрелки игнорируйте. Отвечайте как можно быстрее и точнее\n\nСначала вам предстоит пройти небольшую тренировку. Во время тренировки вам будет показана обратная связь\n\nНажмите ПРОБЕЛ, чтобы начать',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  key_resp_instr = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "train_flanker"
  train_flankerClock = new util.Clock();
  flanker_training = new visual.TextStim({
    win: psychoJS.window,
    name: 'flanker_training',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.07,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  key_resp_training_flanker = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "feedback_flanker"
  feedback_flankerClock = new util.Clock();
  // Run 'Begin Experiment' code from code_3
  fb_train_flan = "";
  
  flanker_training_feedback = new visual.TextStim({
    win: psychoJS.window,
    name: 'flanker_training_feedback',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  // Initialize components for Routine "instr_flanker_main"
  instr_flanker_mainClock = new util.Clock();
  instr_flankr_main = new visual.TextStim({
    win: psychoJS.window,
    name: 'instr_flankr_main',
    text: 'Тренировка закончена\n\nСейчас мы перейдем к основной части эксперимента. Обратной связи (верно/неверно) больше не будет\n\nНажмните ПРОБЕЛ, чтобы продолжить',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  key_resp_instr_main_flanker = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "save"
  saveClock = new util.Clock();
  text = new visual.TextStim({
    win: psychoJS.window,
    name: 'text',
    text: 'Сохраняем данные, не закрывайте страницу…',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  // Create some handy timers
  globalClock = new util.Clock();  // to track the time since experiment started
  routineTimer = new util.CountdownTimer();  // to track time remaining of each (non-slip) routine
  
  return Scheduler.Event.NEXT;
}


var t;
var frameN;
var continueRoutine;
var routineForceEnded;
var rotation_instrMaxDurationReached;
var _skip_instr_rotation_allKeys;
var rotation_instrMaxDuration;
var rotation_instrComponents;
function rotation_instrRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'rotation_instr' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    rotation_instrClock.reset();
    routineTimer.reset();
    rotation_instrMaxDurationReached = false;
    // update component parameters for each repeat
    skip_instr_rotation.keys = undefined;
    skip_instr_rotation.rt = undefined;
    _skip_instr_rotation_allKeys = [];
    psychoJS.experiment.addData('rotation_instr.started', globalClock.getTime());
    rotation_instrMaxDuration = null
    // keep track of which components have finished
    rotation_instrComponents = [];
    rotation_instrComponents.push(instruction_rotation);
    rotation_instrComponents.push(skip_instr_rotation);
    
    for (const thisComponent of rotation_instrComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


function rotation_instrRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'rotation_instr' ---
    // get current time
    t = rotation_instrClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *instruction_rotation* updates
    if (t >= 0.0 && instruction_rotation.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      instruction_rotation.tStart = t;  // (not accounting for frame time here)
      instruction_rotation.frameNStart = frameN;  // exact frame index
      
      instruction_rotation.setAutoDraw(true);
    }
    
    
    // if instruction_rotation is active this frame...
    if (instruction_rotation.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *skip_instr_rotation* updates
    if (t >= 0.0 && skip_instr_rotation.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      skip_instr_rotation.tStart = t;  // (not accounting for frame time here)
      skip_instr_rotation.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { skip_instr_rotation.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { skip_instr_rotation.start(); }); // start on screen flip
      psychoJS.window.callOnFlip(function() { skip_instr_rotation.clearEvents(); });
    }
    
    // if skip_instr_rotation is active this frame...
    if (skip_instr_rotation.status === PsychoJS.Status.STARTED) {
      let theseKeys = skip_instr_rotation.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _skip_instr_rotation_allKeys = _skip_instr_rotation_allKeys.concat(theseKeys);
      if (_skip_instr_rotation_allKeys.length > 0) {
        skip_instr_rotation.keys = _skip_instr_rotation_allKeys[_skip_instr_rotation_allKeys.length - 1].name;  // just the last key pressed
        skip_instr_rotation.rt = _skip_instr_rotation_allKeys[_skip_instr_rotation_allKeys.length - 1].rt;
        skip_instr_rotation.duration = _skip_instr_rotation_allKeys[_skip_instr_rotation_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of rotation_instrComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function rotation_instrRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'rotation_instr' ---
    for (const thisComponent of rotation_instrComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('rotation_instr.stopped', globalClock.getTime());
    // update the trial handler
    if (currentLoop instanceof MultiStairHandler) {
      currentLoop.addResponse(skip_instr_rotation.corr, level);
    }
    psychoJS.experiment.addData('skip_instr_rotation.keys', skip_instr_rotation.keys);
    if (typeof skip_instr_rotation.keys !== 'undefined') {  // we had a response
        psychoJS.experiment.addData('skip_instr_rotation.rt', skip_instr_rotation.rt);
        psychoJS.experiment.addData('skip_instr_rotation.duration', skip_instr_rotation.duration);
        routineTimer.reset();
        }
    
    skip_instr_rotation.stop();
    // the Routine "rotation_instr" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var trials_training_rotation;
function trials_training_rotationLoopBegin(trials_training_rotationLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    trials_training_rotation = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 1, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: 'train_stimuli.csv',
      seed: undefined, name: 'trials_training_rotation'
    });
    psychoJS.experiment.addLoop(trials_training_rotation); // add the loop to the experiment
    currentLoop = trials_training_rotation;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    for (const thisTrials_training_rotation of trials_training_rotation) {
      snapshot = trials_training_rotation.getSnapshot();
      trials_training_rotationLoopScheduler.add(importConditions(snapshot));
      trials_training_rotationLoopScheduler.add(fixRoutineBegin(snapshot));
      trials_training_rotationLoopScheduler.add(fixRoutineEachFrame());
      trials_training_rotationLoopScheduler.add(fixRoutineEnd(snapshot));
      trials_training_rotationLoopScheduler.add(training_rotationRoutineBegin(snapshot));
      trials_training_rotationLoopScheduler.add(training_rotationRoutineEachFrame());
      trials_training_rotationLoopScheduler.add(training_rotationRoutineEnd(snapshot));
      trials_training_rotationLoopScheduler.add(feedback_training_rotationRoutineBegin(snapshot));
      trials_training_rotationLoopScheduler.add(feedback_training_rotationRoutineEachFrame());
      trials_training_rotationLoopScheduler.add(feedback_training_rotationRoutineEnd(snapshot));
      trials_training_rotationLoopScheduler.add(trials_training_rotationLoopEndIteration(trials_training_rotationLoopScheduler, snapshot));
    }
    
    return Scheduler.Event.NEXT;
  }
}


async function trials_training_rotationLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(trials_training_rotation);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function trials_training_rotationLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var trials_main_rotation;
function trials_main_rotationLoopBegin(trials_main_rotationLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    trials_main_rotation = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 1, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: 'main_stimuli.csv',
      seed: undefined, name: 'trials_main_rotation'
    });
    psychoJS.experiment.addLoop(trials_main_rotation); // add the loop to the experiment
    currentLoop = trials_main_rotation;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    for (const thisTrials_main_rotation of trials_main_rotation) {
      snapshot = trials_main_rotation.getSnapshot();
      trials_main_rotationLoopScheduler.add(importConditions(snapshot));
      trials_main_rotationLoopScheduler.add(fixRoutineBegin(snapshot));
      trials_main_rotationLoopScheduler.add(fixRoutineEachFrame());
      trials_main_rotationLoopScheduler.add(fixRoutineEnd(snapshot));
      trials_main_rotationLoopScheduler.add(main_rotationRoutineBegin(snapshot));
      trials_main_rotationLoopScheduler.add(main_rotationRoutineEachFrame());
      trials_main_rotationLoopScheduler.add(main_rotationRoutineEnd(snapshot));
      trials_main_rotationLoopScheduler.add(trials_main_rotationLoopEndIteration(trials_main_rotationLoopScheduler, snapshot));
    }
    
    return Scheduler.Event.NEXT;
  }
}


async function trials_main_rotationLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(trials_main_rotation);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function trials_main_rotationLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var trials;
function trialsLoopBegin(trialsLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    trials = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 2, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: 'flanker.csv',
      seed: undefined, name: 'trials'
    });
    psychoJS.experiment.addLoop(trials); // add the loop to the experiment
    currentLoop = trials;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    for (const thisTrial of trials) {
      snapshot = trials.getSnapshot();
      trialsLoopScheduler.add(importConditions(snapshot));
      trialsLoopScheduler.add(fixRoutineBegin(snapshot));
      trialsLoopScheduler.add(fixRoutineEachFrame());
      trialsLoopScheduler.add(fixRoutineEnd(snapshot));
      trialsLoopScheduler.add(train_flankerRoutineBegin(snapshot));
      trialsLoopScheduler.add(train_flankerRoutineEachFrame());
      trialsLoopScheduler.add(train_flankerRoutineEnd(snapshot));
      trialsLoopScheduler.add(feedback_flankerRoutineBegin(snapshot));
      trialsLoopScheduler.add(feedback_flankerRoutineEachFrame());
      trialsLoopScheduler.add(feedback_flankerRoutineEnd(snapshot));
      trialsLoopScheduler.add(trialsLoopEndIteration(trialsLoopScheduler, snapshot));
    }
    
    return Scheduler.Event.NEXT;
  }
}


async function trialsLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(trials);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function trialsLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var trials_2;
function trials_2LoopBegin(trials_2LoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    trials_2 = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 48, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: 'flanker.csv',
      seed: undefined, name: 'trials_2'
    });
    psychoJS.experiment.addLoop(trials_2); // add the loop to the experiment
    currentLoop = trials_2;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    for (const thisTrial_2 of trials_2) {
      snapshot = trials_2.getSnapshot();
      trials_2LoopScheduler.add(importConditions(snapshot));
      trials_2LoopScheduler.add(fixRoutineBegin(snapshot));
      trials_2LoopScheduler.add(fixRoutineEachFrame());
      trials_2LoopScheduler.add(fixRoutineEnd(snapshot));
      trials_2LoopScheduler.add(train_flankerRoutineBegin(snapshot));
      trials_2LoopScheduler.add(train_flankerRoutineEachFrame());
      trials_2LoopScheduler.add(train_flankerRoutineEnd(snapshot));
      trials_2LoopScheduler.add(trials_2LoopEndIteration(trials_2LoopScheduler, snapshot));
    }
    
    return Scheduler.Event.NEXT;
  }
}


async function trials_2LoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(trials_2);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function trials_2LoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var fixMaxDurationReached;
var fixMaxDuration;
var fixComponents;
function fixRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'fix' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    fixClock.reset(routineTimer.getTime());
    routineTimer.add(1.000000);
    fixMaxDurationReached = false;
    // update component parameters for each repeat
    psychoJS.experiment.addData('fix.started', globalClock.getTime());
    fixMaxDuration = null
    // keep track of which components have finished
    fixComponents = [];
    fixComponents.push(fixation);
    
    for (const thisComponent of fixComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


var frameRemains;
function fixRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'fix' ---
    // get current time
    t = fixClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *fixation* updates
    if (t >= 0.0 && fixation.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      fixation.tStart = t;  // (not accounting for frame time here)
      fixation.frameNStart = frameN;  // exact frame index
      
      fixation.setAutoDraw(true);
    }
    
    
    // if fixation is active this frame...
    if (fixation.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (fixation.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      fixation.tStop = t;  // not accounting for scr refresh
      fixation.frameNStop = frameN;  // exact frame index
      // update status
      fixation.status = PsychoJS.Status.FINISHED;
      fixation.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of fixComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function fixRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'fix' ---
    for (const thisComponent of fixComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('fix.stopped', globalClock.getTime());
    if (routineForceEnded) {
        routineTimer.reset();} else if (fixMaxDurationReached) {
        fixClock.add(fixMaxDuration);
    } else {
        fixClock.add(1.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var training_rotationMaxDurationReached;
var _key_resp_training_rot_allKeys;
var training_rotationMaxDuration;
var training_rotationComponents;
function training_rotationRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'training_rotation' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    training_rotationClock.reset(routineTimer.getTime());
    routineTimer.add(10.000000);
    training_rotationMaxDurationReached = false;
    // update component parameters for each repeat
    train_stimuli_rotation.setImage(stim_pic_train);
    key_resp_training_rot.keys = undefined;
    key_resp_training_rot.rt = undefined;
    _key_resp_training_rot_allKeys = [];
    psychoJS.experiment.addData('training_rotation.started', globalClock.getTime());
    training_rotationMaxDuration = null
    // keep track of which components have finished
    training_rotationComponents = [];
    training_rotationComponents.push(train_stimuli_rotation);
    training_rotationComponents.push(key_resp_training_rot);
    
    for (const thisComponent of training_rotationComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


function training_rotationRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'training_rotation' ---
    // get current time
    t = training_rotationClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *train_stimuli_rotation* updates
    if (t >= 0.0 && train_stimuli_rotation.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      train_stimuli_rotation.tStart = t;  // (not accounting for frame time here)
      train_stimuli_rotation.frameNStart = frameN;  // exact frame index
      
      train_stimuli_rotation.setAutoDraw(true);
    }
    
    
    // if train_stimuli_rotation is active this frame...
    if (train_stimuli_rotation.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 10.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (train_stimuli_rotation.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      train_stimuli_rotation.tStop = t;  // not accounting for scr refresh
      train_stimuli_rotation.frameNStop = frameN;  // exact frame index
      // update status
      train_stimuli_rotation.status = PsychoJS.Status.FINISHED;
      train_stimuli_rotation.setAutoDraw(false);
    }
    
    
    // *key_resp_training_rot* updates
    if (t >= 0.0 && key_resp_training_rot.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      key_resp_training_rot.tStart = t;  // (not accounting for frame time here)
      key_resp_training_rot.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { key_resp_training_rot.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { key_resp_training_rot.start(); }); // start on screen flip
      psychoJS.window.callOnFlip(function() { key_resp_training_rot.clearEvents(); });
    }
    frameRemains = 0.0 + 10 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (key_resp_training_rot.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      key_resp_training_rot.tStop = t;  // not accounting for scr refresh
      key_resp_training_rot.frameNStop = frameN;  // exact frame index
      // update status
      key_resp_training_rot.status = PsychoJS.Status.FINISHED;
      frameRemains = 0.0 + 10 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (key_resp_training_rot.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        key_resp_training_rot.tStop = t;  // not accounting for scr refresh
        key_resp_training_rot.frameNStop = frameN;  // exact frame index
        // update status
        key_resp_training_rot.status = PsychoJS.Status.FINISHED;
        key_resp_training_rot.status = PsychoJS.Status.FINISHED;
          }
        
      }
      
      // if key_resp_training_rot is active this frame...
      if (key_resp_training_rot.status === PsychoJS.Status.STARTED) {
        let theseKeys = key_resp_training_rot.getKeys({
          keyList: typeof ['left','right'] === 'string' ? [['left','right']] : ['left','right'], 
          waitRelease: false
        });
        _key_resp_training_rot_allKeys = _key_resp_training_rot_allKeys.concat(theseKeys);
        if (_key_resp_training_rot_allKeys.length > 0) {
          key_resp_training_rot.keys = _key_resp_training_rot_allKeys[_key_resp_training_rot_allKeys.length - 1].name;  // just the last key pressed
          key_resp_training_rot.rt = _key_resp_training_rot_allKeys[_key_resp_training_rot_allKeys.length - 1].rt;
          key_resp_training_rot.duration = _key_resp_training_rot_allKeys[_key_resp_training_rot_allKeys.length - 1].duration;
          // was this correct?
          if (key_resp_training_rot.keys == corr_train) {
              key_resp_training_rot.corr = 1;
          } else {
              key_resp_training_rot.corr = 0;
          }
          // a response ends the routine
          continueRoutine = false;
        }
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      for (const thisComponent of training_rotationComponents)
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
          break;
        }
      
      // refresh the screen if continuing
      if (continueRoutine && routineTimer.getTime() > 0) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function training_rotationRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'training_rotation' ---
      for (const thisComponent of training_rotationComponents) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      }
      psychoJS.experiment.addData('training_rotation.stopped', globalClock.getTime());
      // was no response the correct answer?!
      if (key_resp_training_rot.keys === undefined) {
        if (['None','none',undefined].includes(corr_train)) {
           key_resp_training_rot.corr = 1;  // correct non-response
        } else {
           key_resp_training_rot.corr = 0;  // failed to respond (incorrectly)
        }
      }
      // store data for current loop
      // update the trial handler
      if (currentLoop instanceof MultiStairHandler) {
        currentLoop.addResponse(key_resp_training_rot.corr, level);
      }
      psychoJS.experiment.addData('key_resp_training_rot.keys', key_resp_training_rot.keys);
      psychoJS.experiment.addData('key_resp_training_rot.corr', key_resp_training_rot.corr);
      if (typeof key_resp_training_rot.keys !== 'undefined') {  // we had a response
          psychoJS.experiment.addData('key_resp_training_rot.rt', key_resp_training_rot.rt);
          psychoJS.experiment.addData('key_resp_training_rot.duration', key_resp_training_rot.duration);
          routineTimer.reset();
          }
      
      key_resp_training_rot.stop();
      if (routineForceEnded) {
          routineTimer.reset();} else if (training_rotationMaxDurationReached) {
          training_rotationClock.add(training_rotationMaxDuration);
      } else {
          training_rotationClock.add(10.000000);
      }
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
var feedback_training_rotationMaxDurationReached;
var feedback_training_rotationMaxDuration;
var feedback_training_rotationComponents;
function feedback_training_rotationRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'feedback_training_rotation' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      feedback_training_rotationClock.reset(routineTimer.getTime());
      routineTimer.add(1.000000);
      feedback_training_rotationMaxDurationReached = false;
      // update component parameters for each repeat
      // Run 'Begin Routine' code from code
      if (key_resp_training_rot.keys) {
          if (key_resp_training_rot.corr) {
              fb_train_rot = "\u0412\u0435\u0440\u043d\u043e";
          } else {
              fb_train_rot = "\u041d\u0435\u0432\u0435\u0440\u043d\u043e";
          }
      }
      
      training_feedback_rot.setText(fb_train_rot);
      psychoJS.experiment.addData('feedback_training_rotation.started', globalClock.getTime());
      feedback_training_rotationMaxDuration = null
      // keep track of which components have finished
      feedback_training_rotationComponents = [];
      feedback_training_rotationComponents.push(training_feedback_rot);
      
      for (const thisComponent of feedback_training_rotationComponents)
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
      return Scheduler.Event.NEXT;
    }
  }
  
  
function feedback_training_rotationRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'feedback_training_rotation' ---
      // get current time
      t = feedback_training_rotationClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *training_feedback_rot* updates
      if (t >= 0.0 && training_feedback_rot.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        training_feedback_rot.tStart = t;  // (not accounting for frame time here)
        training_feedback_rot.frameNStart = frameN;  // exact frame index
        
        training_feedback_rot.setAutoDraw(true);
      }
      
      
      // if training_feedback_rot is active this frame...
      if (training_feedback_rot.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (training_feedback_rot.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        training_feedback_rot.tStop = t;  // not accounting for scr refresh
        training_feedback_rot.frameNStop = frameN;  // exact frame index
        // update status
        training_feedback_rot.status = PsychoJS.Status.FINISHED;
        training_feedback_rot.setAutoDraw(false);
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      for (const thisComponent of feedback_training_rotationComponents)
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
          break;
        }
      
      // refresh the screen if continuing
      if (continueRoutine && routineTimer.getTime() > 0) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function feedback_training_rotationRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'feedback_training_rotation' ---
      for (const thisComponent of feedback_training_rotationComponents) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      }
      psychoJS.experiment.addData('feedback_training_rotation.stopped', globalClock.getTime());
      if (routineForceEnded) {
          routineTimer.reset();} else if (feedback_training_rotationMaxDurationReached) {
          feedback_training_rotationClock.add(feedback_training_rotationMaxDuration);
      } else {
          feedback_training_rotationClock.add(1.000000);
      }
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
var main_rotation_instrMaxDurationReached;
var _key_resp_instr_main_rotation_allKeys;
var main_rotation_instrMaxDuration;
var main_rotation_instrComponents;
function main_rotation_instrRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'main_rotation_instr' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      main_rotation_instrClock.reset();
      routineTimer.reset();
      main_rotation_instrMaxDurationReached = false;
      // update component parameters for each repeat
      key_resp_instr_main_rotation.keys = undefined;
      key_resp_instr_main_rotation.rt = undefined;
      _key_resp_instr_main_rotation_allKeys = [];
      psychoJS.experiment.addData('main_rotation_instr.started', globalClock.getTime());
      main_rotation_instrMaxDuration = null
      // keep track of which components have finished
      main_rotation_instrComponents = [];
      main_rotation_instrComponents.push(main_instr_rot);
      main_rotation_instrComponents.push(key_resp_instr_main_rotation);
      
      for (const thisComponent of main_rotation_instrComponents)
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
      return Scheduler.Event.NEXT;
    }
  }
  
  
function main_rotation_instrRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'main_rotation_instr' ---
      // get current time
      t = main_rotation_instrClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *main_instr_rot* updates
      if (t >= 0.0 && main_instr_rot.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        main_instr_rot.tStart = t;  // (not accounting for frame time here)
        main_instr_rot.frameNStart = frameN;  // exact frame index
        
        main_instr_rot.setAutoDraw(true);
      }
      
      
      // if main_instr_rot is active this frame...
      if (main_instr_rot.status === PsychoJS.Status.STARTED) {
      }
      
      
      // *key_resp_instr_main_rotation* updates
      if (t >= 0.0 && key_resp_instr_main_rotation.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        key_resp_instr_main_rotation.tStart = t;  // (not accounting for frame time here)
        key_resp_instr_main_rotation.frameNStart = frameN;  // exact frame index
        
        // keyboard checking is just starting
        psychoJS.window.callOnFlip(function() { key_resp_instr_main_rotation.clock.reset(); });  // t=0 on next screen flip
        psychoJS.window.callOnFlip(function() { key_resp_instr_main_rotation.start(); }); // start on screen flip
        psychoJS.window.callOnFlip(function() { key_resp_instr_main_rotation.clearEvents(); });
      }
      
      // if key_resp_instr_main_rotation is active this frame...
      if (key_resp_instr_main_rotation.status === PsychoJS.Status.STARTED) {
        let theseKeys = key_resp_instr_main_rotation.getKeys({
          keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
          waitRelease: false
        });
        _key_resp_instr_main_rotation_allKeys = _key_resp_instr_main_rotation_allKeys.concat(theseKeys);
        if (_key_resp_instr_main_rotation_allKeys.length > 0) {
          key_resp_instr_main_rotation.keys = _key_resp_instr_main_rotation_allKeys[_key_resp_instr_main_rotation_allKeys.length - 1].name;  // just the last key pressed
          key_resp_instr_main_rotation.rt = _key_resp_instr_main_rotation_allKeys[_key_resp_instr_main_rotation_allKeys.length - 1].rt;
          key_resp_instr_main_rotation.duration = _key_resp_instr_main_rotation_allKeys[_key_resp_instr_main_rotation_allKeys.length - 1].duration;
          // a response ends the routine
          continueRoutine = false;
        }
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      for (const thisComponent of main_rotation_instrComponents)
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
          break;
        }
      
      // refresh the screen if continuing
      if (continueRoutine) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function main_rotation_instrRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'main_rotation_instr' ---
      for (const thisComponent of main_rotation_instrComponents) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      }
      psychoJS.experiment.addData('main_rotation_instr.stopped', globalClock.getTime());
      // update the trial handler
      if (currentLoop instanceof MultiStairHandler) {
        currentLoop.addResponse(key_resp_instr_main_rotation.corr, level);
      }
      psychoJS.experiment.addData('key_resp_instr_main_rotation.keys', key_resp_instr_main_rotation.keys);
      if (typeof key_resp_instr_main_rotation.keys !== 'undefined') {  // we had a response
          psychoJS.experiment.addData('key_resp_instr_main_rotation.rt', key_resp_instr_main_rotation.rt);
          psychoJS.experiment.addData('key_resp_instr_main_rotation.duration', key_resp_instr_main_rotation.duration);
          routineTimer.reset();
          }
      
      key_resp_instr_main_rotation.stop();
      // the Routine "main_rotation_instr" was not non-slip safe, so reset the non-slip timer
      routineTimer.reset();
      
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
var main_rotationMaxDurationReached;
var _key_resp_main_rot_allKeys;
var main_rotationMaxDuration;
var main_rotationComponents;
function main_rotationRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'main_rotation' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      main_rotationClock.reset(routineTimer.getTime());
      routineTimer.add(5.000000);
      main_rotationMaxDurationReached = false;
      // update component parameters for each repeat
      key_resp_main_rot.keys = undefined;
      key_resp_main_rot.rt = undefined;
      _key_resp_main_rot_allKeys = [];
      psychoJS.experiment.addData('main_rotation.started', globalClock.getTime());
      main_rotationMaxDuration = null
      // keep track of which components have finished
      main_rotationComponents = [];
      main_rotationComponents.push(main_stimuli_rotation);
      main_rotationComponents.push(key_resp_main_rot);
      
      for (const thisComponent of main_rotationComponents)
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
      return Scheduler.Event.NEXT;
    }
  }
  
  
function main_rotationRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'main_rotation' ---
      // get current time
      t = main_rotationClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *main_stimuli_rotation* updates
      if (t >= 0.0 && main_stimuli_rotation.status === PsychoJS.Status.NOT_STARTED) {
        // update params
        main_stimuli_rotation.setImage(stim_pic, false);
        // keep track of start time/frame for later
        main_stimuli_rotation.tStart = t;  // (not accounting for frame time here)
        main_stimuli_rotation.frameNStart = frameN;  // exact frame index
        
        main_stimuli_rotation.setAutoDraw(true);
      }
      
      
      // if main_stimuli_rotation is active this frame...
      if (main_stimuli_rotation.status === PsychoJS.Status.STARTED) {
        // update params
        main_stimuli_rotation.setImage(stim_pic, false);
      }
      
      frameRemains = 0.0 + 5.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (main_stimuli_rotation.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        main_stimuli_rotation.tStop = t;  // not accounting for scr refresh
        main_stimuli_rotation.frameNStop = frameN;  // exact frame index
        // update status
        main_stimuli_rotation.status = PsychoJS.Status.FINISHED;
        main_stimuli_rotation.setAutoDraw(false);
      }
      
      
      // *key_resp_main_rot* updates
      if (t >= 0.0 && key_resp_main_rot.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        key_resp_main_rot.tStart = t;  // (not accounting for frame time here)
        key_resp_main_rot.frameNStart = frameN;  // exact frame index
        
        // keyboard checking is just starting
        psychoJS.window.callOnFlip(function() { key_resp_main_rot.clock.reset(); });  // t=0 on next screen flip
        psychoJS.window.callOnFlip(function() { key_resp_main_rot.start(); }); // start on screen flip
        psychoJS.window.callOnFlip(function() { key_resp_main_rot.clearEvents(); });
      }
      frameRemains = 0.0 + 5 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (key_resp_main_rot.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        key_resp_main_rot.tStop = t;  // not accounting for scr refresh
        key_resp_main_rot.frameNStop = frameN;  // exact frame index
        // update status
        key_resp_main_rot.status = PsychoJS.Status.FINISHED;
        frameRemains = 0.0 + 5 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
        if (key_resp_main_rot.status === PsychoJS.Status.STARTED && t >= frameRemains) {
          // keep track of stop time/frame for later
          key_resp_main_rot.tStop = t;  // not accounting for scr refresh
          key_resp_main_rot.frameNStop = frameN;  // exact frame index
          // update status
          key_resp_main_rot.status = PsychoJS.Status.FINISHED;
          key_resp_main_rot.status = PsychoJS.Status.FINISHED;
            }
          
        }
        
        // if key_resp_main_rot is active this frame...
        if (key_resp_main_rot.status === PsychoJS.Status.STARTED) {
          let theseKeys = key_resp_main_rot.getKeys({
            keyList: typeof ['left','right'] === 'string' ? [['left','right']] : ['left','right'], 
            waitRelease: false
          });
          _key_resp_main_rot_allKeys = _key_resp_main_rot_allKeys.concat(theseKeys);
          if (_key_resp_main_rot_allKeys.length > 0) {
            key_resp_main_rot.keys = _key_resp_main_rot_allKeys[_key_resp_main_rot_allKeys.length - 1].name;  // just the last key pressed
            key_resp_main_rot.rt = _key_resp_main_rot_allKeys[_key_resp_main_rot_allKeys.length - 1].rt;
            key_resp_main_rot.duration = _key_resp_main_rot_allKeys[_key_resp_main_rot_allKeys.length - 1].duration;
            // was this correct?
            if (key_resp_main_rot.keys == corr) {
                key_resp_main_rot.corr = 1;
            } else {
                key_resp_main_rot.corr = 0;
            }
            // a response ends the routine
            continueRoutine = false;
          }
        }
        
        // check for quit (typically the Esc key)
        if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
          return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
        }
        
        // check if the Routine should terminate
        if (!continueRoutine) {  // a component has requested a forced-end of Routine
          routineForceEnded = true;
          return Scheduler.Event.NEXT;
        }
        
        continueRoutine = false;  // reverts to True if at least one component still running
        for (const thisComponent of main_rotationComponents)
          if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
            continueRoutine = true;
            break;
          }
        
        // refresh the screen if continuing
        if (continueRoutine && routineTimer.getTime() > 0) {
          return Scheduler.Event.FLIP_REPEAT;
        } else {
          return Scheduler.Event.NEXT;
        }
      };
    }
    
    
function main_rotationRoutineEnd(snapshot) {
      return async function () {
        //--- Ending Routine 'main_rotation' ---
        for (const thisComponent of main_rotationComponents) {
          if (typeof thisComponent.setAutoDraw === 'function') {
            thisComponent.setAutoDraw(false);
          }
        }
        psychoJS.experiment.addData('main_rotation.stopped', globalClock.getTime());
        // was no response the correct answer?!
        if (key_resp_main_rot.keys === undefined) {
          if (['None','none',undefined].includes(corr)) {
             key_resp_main_rot.corr = 1;  // correct non-response
          } else {
             key_resp_main_rot.corr = 0;  // failed to respond (incorrectly)
          }
        }
        // store data for current loop
        // update the trial handler
        if (currentLoop instanceof MultiStairHandler) {
          currentLoop.addResponse(key_resp_main_rot.corr, level);
        }
        psychoJS.experiment.addData('key_resp_main_rot.keys', key_resp_main_rot.keys);
        psychoJS.experiment.addData('key_resp_main_rot.corr', key_resp_main_rot.corr);
        if (typeof key_resp_main_rot.keys !== 'undefined') {  // we had a response
            psychoJS.experiment.addData('key_resp_main_rot.rt', key_resp_main_rot.rt);
            psychoJS.experiment.addData('key_resp_main_rot.duration', key_resp_main_rot.duration);
            routineTimer.reset();
            }
        
        key_resp_main_rot.stop();
        if (routineForceEnded) {
            routineTimer.reset();} else if (main_rotationMaxDurationReached) {
            main_rotationClock.add(main_rotationMaxDuration);
        } else {
            main_rotationClock.add(5.000000);
        }
        // Routines running outside a loop should always advance the datafile row
        if (currentLoop === psychoJS.experiment) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        return Scheduler.Event.NEXT;
      }
    }
    
    
var instr_flankerMaxDurationReached;
var _key_resp_instr_allKeys;
var instr_flankerMaxDuration;
var instr_flankerComponents;
function instr_flankerRoutineBegin(snapshot) {
      return async function () {
        TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
        
        //--- Prepare to start Routine 'instr_flanker' ---
        t = 0;
        frameN = -1;
        continueRoutine = true; // until we're told otherwise
        // keep track of whether this Routine was forcibly ended
        routineForceEnded = false;
        instr_flankerClock.reset();
        routineTimer.reset();
        instr_flankerMaxDurationReached = false;
        // update component parameters for each repeat
        key_resp_instr.keys = undefined;
        key_resp_instr.rt = undefined;
        _key_resp_instr_allKeys = [];
        psychoJS.experiment.addData('instr_flanker.started', globalClock.getTime());
        instr_flankerMaxDuration = null
        // keep track of which components have finished
        instr_flankerComponents = [];
        instr_flankerComponents.push(text_instr_flanker);
        instr_flankerComponents.push(key_resp_instr);
        
        for (const thisComponent of instr_flankerComponents)
          if ('status' in thisComponent)
            thisComponent.status = PsychoJS.Status.NOT_STARTED;
        return Scheduler.Event.NEXT;
      }
    }
    
    
function instr_flankerRoutineEachFrame() {
      return async function () {
        //--- Loop for each frame of Routine 'instr_flanker' ---
        // get current time
        t = instr_flankerClock.getTime();
        frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
        // update/draw components on each frame
        
        // *text_instr_flanker* updates
        if (t >= 0.0 && text_instr_flanker.status === PsychoJS.Status.NOT_STARTED) {
          // keep track of start time/frame for later
          text_instr_flanker.tStart = t;  // (not accounting for frame time here)
          text_instr_flanker.frameNStart = frameN;  // exact frame index
          
          text_instr_flanker.setAutoDraw(true);
        }
        
        
        // if text_instr_flanker is active this frame...
        if (text_instr_flanker.status === PsychoJS.Status.STARTED) {
        }
        
        
        // *key_resp_instr* updates
        if (t >= 0.0 && key_resp_instr.status === PsychoJS.Status.NOT_STARTED) {
          // keep track of start time/frame for later
          key_resp_instr.tStart = t;  // (not accounting for frame time here)
          key_resp_instr.frameNStart = frameN;  // exact frame index
          
          // keyboard checking is just starting
          psychoJS.window.callOnFlip(function() { key_resp_instr.clock.reset(); });  // t=0 on next screen flip
          psychoJS.window.callOnFlip(function() { key_resp_instr.start(); }); // start on screen flip
          psychoJS.window.callOnFlip(function() { key_resp_instr.clearEvents(); });
        }
        
        // if key_resp_instr is active this frame...
        if (key_resp_instr.status === PsychoJS.Status.STARTED) {
          let theseKeys = key_resp_instr.getKeys({
            keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
            waitRelease: false
          });
          _key_resp_instr_allKeys = _key_resp_instr_allKeys.concat(theseKeys);
          if (_key_resp_instr_allKeys.length > 0) {
            key_resp_instr.keys = _key_resp_instr_allKeys[_key_resp_instr_allKeys.length - 1].name;  // just the last key pressed
            key_resp_instr.rt = _key_resp_instr_allKeys[_key_resp_instr_allKeys.length - 1].rt;
            key_resp_instr.duration = _key_resp_instr_allKeys[_key_resp_instr_allKeys.length - 1].duration;
            // a response ends the routine
            continueRoutine = false;
          }
        }
        
        // check for quit (typically the Esc key)
        if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
          return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
        }
        
        // check if the Routine should terminate
        if (!continueRoutine) {  // a component has requested a forced-end of Routine
          routineForceEnded = true;
          return Scheduler.Event.NEXT;
        }
        
        continueRoutine = false;  // reverts to True if at least one component still running
        for (const thisComponent of instr_flankerComponents)
          if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
            continueRoutine = true;
            break;
          }
        
        // refresh the screen if continuing
        if (continueRoutine) {
          return Scheduler.Event.FLIP_REPEAT;
        } else {
          return Scheduler.Event.NEXT;
        }
      };
    }
    
    
function instr_flankerRoutineEnd(snapshot) {
      return async function () {
        //--- Ending Routine 'instr_flanker' ---
        for (const thisComponent of instr_flankerComponents) {
          if (typeof thisComponent.setAutoDraw === 'function') {
            thisComponent.setAutoDraw(false);
          }
        }
        psychoJS.experiment.addData('instr_flanker.stopped', globalClock.getTime());
        // update the trial handler
        if (currentLoop instanceof MultiStairHandler) {
          currentLoop.addResponse(key_resp_instr.corr, level);
        }
        psychoJS.experiment.addData('key_resp_instr.keys', key_resp_instr.keys);
        if (typeof key_resp_instr.keys !== 'undefined') {  // we had a response
            psychoJS.experiment.addData('key_resp_instr.rt', key_resp_instr.rt);
            psychoJS.experiment.addData('key_resp_instr.duration', key_resp_instr.duration);
            routineTimer.reset();
            }
        
        key_resp_instr.stop();
        // the Routine "instr_flanker" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset();
        
        // Routines running outside a loop should always advance the datafile row
        if (currentLoop === psychoJS.experiment) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        return Scheduler.Event.NEXT;
      }
    }
    
    
var train_flankerMaxDurationReached;
var _key_resp_training_flanker_allKeys;
var train_flankerMaxDuration;
var train_flankerComponents;
function train_flankerRoutineBegin(snapshot) {
      return async function () {
        TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
        
        //--- Prepare to start Routine 'train_flanker' ---
        t = 0;
        frameN = -1;
        continueRoutine = true; // until we're told otherwise
        // keep track of whether this Routine was forcibly ended
        routineForceEnded = false;
        train_flankerClock.reset(routineTimer.getTime());
        routineTimer.add(2.000000);
        train_flankerMaxDurationReached = false;
        // update component parameters for each repeat
        flanker_training.setText(stim_flanker);
        key_resp_training_flanker.keys = undefined;
        key_resp_training_flanker.rt = undefined;
        _key_resp_training_flanker_allKeys = [];
        psychoJS.experiment.addData('train_flanker.started', globalClock.getTime());
        train_flankerMaxDuration = null
        // keep track of which components have finished
        train_flankerComponents = [];
        train_flankerComponents.push(flanker_training);
        train_flankerComponents.push(key_resp_training_flanker);
        
        for (const thisComponent of train_flankerComponents)
          if ('status' in thisComponent)
            thisComponent.status = PsychoJS.Status.NOT_STARTED;
        return Scheduler.Event.NEXT;
      }
    }
    
    
function train_flankerRoutineEachFrame() {
      return async function () {
        //--- Loop for each frame of Routine 'train_flanker' ---
        // get current time
        t = train_flankerClock.getTime();
        frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
        // update/draw components on each frame
        
        // *flanker_training* updates
        if (t >= 0.0 && flanker_training.status === PsychoJS.Status.NOT_STARTED) {
          // keep track of start time/frame for later
          flanker_training.tStart = t;  // (not accounting for frame time here)
          flanker_training.frameNStart = frameN;  // exact frame index
          
          flanker_training.setAutoDraw(true);
        }
        
        
        // if flanker_training is active this frame...
        if (flanker_training.status === PsychoJS.Status.STARTED) {
        }
        
        frameRemains = 0.0 + 2.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
        if (flanker_training.status === PsychoJS.Status.STARTED && t >= frameRemains) {
          // keep track of stop time/frame for later
          flanker_training.tStop = t;  // not accounting for scr refresh
          flanker_training.frameNStop = frameN;  // exact frame index
          // update status
          flanker_training.status = PsychoJS.Status.FINISHED;
          flanker_training.setAutoDraw(false);
        }
        
        
        // *key_resp_training_flanker* updates
        if (t >= 0.0 && key_resp_training_flanker.status === PsychoJS.Status.NOT_STARTED) {
          // keep track of start time/frame for later
          key_resp_training_flanker.tStart = t;  // (not accounting for frame time here)
          key_resp_training_flanker.frameNStart = frameN;  // exact frame index
          
          // keyboard checking is just starting
          psychoJS.window.callOnFlip(function() { key_resp_training_flanker.clock.reset(); });  // t=0 on next screen flip
          psychoJS.window.callOnFlip(function() { key_resp_training_flanker.start(); }); // start on screen flip
          psychoJS.window.callOnFlip(function() { key_resp_training_flanker.clearEvents(); });
        }
        frameRemains = 0.0 + 2 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
        if (key_resp_training_flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
          // keep track of stop time/frame for later
          key_resp_training_flanker.tStop = t;  // not accounting for scr refresh
          key_resp_training_flanker.frameNStop = frameN;  // exact frame index
          // update status
          key_resp_training_flanker.status = PsychoJS.Status.FINISHED;
          frameRemains = 0.0 + 2 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
          if (key_resp_training_flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
            // keep track of stop time/frame for later
            key_resp_training_flanker.tStop = t;  // not accounting for scr refresh
            key_resp_training_flanker.frameNStop = frameN;  // exact frame index
            // update status
            key_resp_training_flanker.status = PsychoJS.Status.FINISHED;
            key_resp_training_flanker.status = PsychoJS.Status.FINISHED;
              }
            
          }
          
          // if key_resp_training_flanker is active this frame...
          if (key_resp_training_flanker.status === PsychoJS.Status.STARTED) {
            let theseKeys = key_resp_training_flanker.getKeys({
              keyList: typeof ['left','right'] === 'string' ? [['left','right']] : ['left','right'], 
              waitRelease: false
            });
            _key_resp_training_flanker_allKeys = _key_resp_training_flanker_allKeys.concat(theseKeys);
            if (_key_resp_training_flanker_allKeys.length > 0) {
              key_resp_training_flanker.keys = _key_resp_training_flanker_allKeys[_key_resp_training_flanker_allKeys.length - 1].name;  // just the last key pressed
              key_resp_training_flanker.rt = _key_resp_training_flanker_allKeys[_key_resp_training_flanker_allKeys.length - 1].rt;
              key_resp_training_flanker.duration = _key_resp_training_flanker_allKeys[_key_resp_training_flanker_allKeys.length - 1].duration;
              // was this correct?
              if (key_resp_training_flanker.keys == corr_flanker) {
                  key_resp_training_flanker.corr = 1;
              } else {
                  key_resp_training_flanker.corr = 0;
              }
              // a response ends the routine
              continueRoutine = false;
            }
          }
          
          // check for quit (typically the Esc key)
          if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
            return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
          }
          
          // check if the Routine should terminate
          if (!continueRoutine) {  // a component has requested a forced-end of Routine
            routineForceEnded = true;
            return Scheduler.Event.NEXT;
          }
          
          continueRoutine = false;  // reverts to True if at least one component still running
          for (const thisComponent of train_flankerComponents)
            if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
              continueRoutine = true;
              break;
            }
          
          // refresh the screen if continuing
          if (continueRoutine && routineTimer.getTime() > 0) {
            return Scheduler.Event.FLIP_REPEAT;
          } else {
            return Scheduler.Event.NEXT;
          }
        };
      }
      
      
function train_flankerRoutineEnd(snapshot) {
        return async function () {
          //--- Ending Routine 'train_flanker' ---
          for (const thisComponent of train_flankerComponents) {
            if (typeof thisComponent.setAutoDraw === 'function') {
              thisComponent.setAutoDraw(false);
            }
          }
          psychoJS.experiment.addData('train_flanker.stopped', globalClock.getTime());
          // was no response the correct answer?!
          if (key_resp_training_flanker.keys === undefined) {
            if (['None','none',undefined].includes(corr_flanker)) {
               key_resp_training_flanker.corr = 1;  // correct non-response
            } else {
               key_resp_training_flanker.corr = 0;  // failed to respond (incorrectly)
            }
          }
          // store data for current loop
          // update the trial handler
          if (currentLoop instanceof MultiStairHandler) {
            currentLoop.addResponse(key_resp_training_flanker.corr, level);
          }
          psychoJS.experiment.addData('key_resp_training_flanker.keys', key_resp_training_flanker.keys);
          psychoJS.experiment.addData('key_resp_training_flanker.corr', key_resp_training_flanker.corr);
          if (typeof key_resp_training_flanker.keys !== 'undefined') {  // we had a response
              psychoJS.experiment.addData('key_resp_training_flanker.rt', key_resp_training_flanker.rt);
              psychoJS.experiment.addData('key_resp_training_flanker.duration', key_resp_training_flanker.duration);
              routineTimer.reset();
              }
          
          key_resp_training_flanker.stop();
          if (routineForceEnded) {
              routineTimer.reset();} else if (train_flankerMaxDurationReached) {
              train_flankerClock.add(train_flankerMaxDuration);
          } else {
              train_flankerClock.add(2.000000);
          }
          // Routines running outside a loop should always advance the datafile row
          if (currentLoop === psychoJS.experiment) {
            psychoJS.experiment.nextEntry(snapshot);
          }
          return Scheduler.Event.NEXT;
        }
      }
      
      
var feedback_flankerMaxDurationReached;
var feedback_flankerMaxDuration;
var feedback_flankerComponents;
function feedback_flankerRoutineBegin(snapshot) {
        return async function () {
          TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
          
          //--- Prepare to start Routine 'feedback_flanker' ---
          t = 0;
          frameN = -1;
          continueRoutine = true; // until we're told otherwise
          // keep track of whether this Routine was forcibly ended
          routineForceEnded = false;
          feedback_flankerClock.reset(routineTimer.getTime());
          routineTimer.add(1.000000);
          feedback_flankerMaxDurationReached = false;
          // update component parameters for each repeat
          // Run 'Begin Routine' code from code_3
          if (key_resp_training_flanker.keys) {
              if (key_resp_training_flanker.corr) {
                  fb_train_flan = "\u0412\u0435\u0440\u043d\u043e";
              } else {
                  fb_train_flan = "\u041d\u0435\u0432\u0435\u0440\u043d\u043e";
              }
          }
          
          flanker_training_feedback.setText(fb_train_flan);
          psychoJS.experiment.addData('feedback_flanker.started', globalClock.getTime());
          feedback_flankerMaxDuration = null
          // keep track of which components have finished
          feedback_flankerComponents = [];
          feedback_flankerComponents.push(flanker_training_feedback);
          
          for (const thisComponent of feedback_flankerComponents)
            if ('status' in thisComponent)
              thisComponent.status = PsychoJS.Status.NOT_STARTED;
          return Scheduler.Event.NEXT;
        }
      }
      
      
function feedback_flankerRoutineEachFrame() {
        return async function () {
          //--- Loop for each frame of Routine 'feedback_flanker' ---
          // get current time
          t = feedback_flankerClock.getTime();
          frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
          // update/draw components on each frame
          
          // *flanker_training_feedback* updates
          if (t >= 0.0 && flanker_training_feedback.status === PsychoJS.Status.NOT_STARTED) {
            // keep track of start time/frame for later
            flanker_training_feedback.tStart = t;  // (not accounting for frame time here)
            flanker_training_feedback.frameNStart = frameN;  // exact frame index
            
            flanker_training_feedback.setAutoDraw(true);
          }
          
          
          // if flanker_training_feedback is active this frame...
          if (flanker_training_feedback.status === PsychoJS.Status.STARTED) {
          }
          
          frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
          if (flanker_training_feedback.status === PsychoJS.Status.STARTED && t >= frameRemains) {
            // keep track of stop time/frame for later
            flanker_training_feedback.tStop = t;  // not accounting for scr refresh
            flanker_training_feedback.frameNStop = frameN;  // exact frame index
            // update status
            flanker_training_feedback.status = PsychoJS.Status.FINISHED;
            flanker_training_feedback.setAutoDraw(false);
          }
          
          // check for quit (typically the Esc key)
          if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
            return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
          }
          
          // check if the Routine should terminate
          if (!continueRoutine) {  // a component has requested a forced-end of Routine
            routineForceEnded = true;
            return Scheduler.Event.NEXT;
          }
          
          continueRoutine = false;  // reverts to True if at least one component still running
          for (const thisComponent of feedback_flankerComponents)
            if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
              continueRoutine = true;
              break;
            }
          
          // refresh the screen if continuing
          if (continueRoutine && routineTimer.getTime() > 0) {
            return Scheduler.Event.FLIP_REPEAT;
          } else {
            return Scheduler.Event.NEXT;
          }
        };
      }
      
      
function feedback_flankerRoutineEnd(snapshot) {
        return async function () {
          //--- Ending Routine 'feedback_flanker' ---
          for (const thisComponent of feedback_flankerComponents) {
            if (typeof thisComponent.setAutoDraw === 'function') {
              thisComponent.setAutoDraw(false);
            }
          }
          psychoJS.experiment.addData('feedback_flanker.stopped', globalClock.getTime());
          if (routineForceEnded) {
              routineTimer.reset();} else if (feedback_flankerMaxDurationReached) {
              feedback_flankerClock.add(feedback_flankerMaxDuration);
          } else {
              feedback_flankerClock.add(1.000000);
          }
          // Routines running outside a loop should always advance the datafile row
          if (currentLoop === psychoJS.experiment) {
            psychoJS.experiment.nextEntry(snapshot);
          }
          return Scheduler.Event.NEXT;
        }
      }
      
      
var instr_flanker_mainMaxDurationReached;
var _key_resp_instr_main_flanker_allKeys;
var instr_flanker_mainMaxDuration;
var instr_flanker_mainComponents;
function instr_flanker_mainRoutineBegin(snapshot) {
        return async function () {
          TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
          
          //--- Prepare to start Routine 'instr_flanker_main' ---
          t = 0;
          frameN = -1;
          continueRoutine = true; // until we're told otherwise
          // keep track of whether this Routine was forcibly ended
          routineForceEnded = false;
          instr_flanker_mainClock.reset();
          routineTimer.reset();
          instr_flanker_mainMaxDurationReached = false;
          // update component parameters for each repeat
          key_resp_instr_main_flanker.keys = undefined;
          key_resp_instr_main_flanker.rt = undefined;
          _key_resp_instr_main_flanker_allKeys = [];
          psychoJS.experiment.addData('instr_flanker_main.started', globalClock.getTime());
          instr_flanker_mainMaxDuration = null
          // keep track of which components have finished
          instr_flanker_mainComponents = [];
          instr_flanker_mainComponents.push(instr_flankr_main);
          instr_flanker_mainComponents.push(key_resp_instr_main_flanker);
          
          for (const thisComponent of instr_flanker_mainComponents)
            if ('status' in thisComponent)
              thisComponent.status = PsychoJS.Status.NOT_STARTED;
          return Scheduler.Event.NEXT;
        }
      }
      
      
function instr_flanker_mainRoutineEachFrame() {
        return async function () {
          //--- Loop for each frame of Routine 'instr_flanker_main' ---
          // get current time
          t = instr_flanker_mainClock.getTime();
          frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
          // update/draw components on each frame
          
          // *instr_flankr_main* updates
          if (t >= 0.0 && instr_flankr_main.status === PsychoJS.Status.NOT_STARTED) {
            // keep track of start time/frame for later
            instr_flankr_main.tStart = t;  // (not accounting for frame time here)
            instr_flankr_main.frameNStart = frameN;  // exact frame index
            
            instr_flankr_main.setAutoDraw(true);
          }
          
          
          // if instr_flankr_main is active this frame...
          if (instr_flankr_main.status === PsychoJS.Status.STARTED) {
          }
          
          
          // *key_resp_instr_main_flanker* updates
          if (t >= 0.0 && key_resp_instr_main_flanker.status === PsychoJS.Status.NOT_STARTED) {
            // keep track of start time/frame for later
            key_resp_instr_main_flanker.tStart = t;  // (not accounting for frame time here)
            key_resp_instr_main_flanker.frameNStart = frameN;  // exact frame index
            
            // keyboard checking is just starting
            psychoJS.window.callOnFlip(function() { key_resp_instr_main_flanker.clock.reset(); });  // t=0 on next screen flip
            psychoJS.window.callOnFlip(function() { key_resp_instr_main_flanker.start(); }); // start on screen flip
            psychoJS.window.callOnFlip(function() { key_resp_instr_main_flanker.clearEvents(); });
          }
          
          // if key_resp_instr_main_flanker is active this frame...
          if (key_resp_instr_main_flanker.status === PsychoJS.Status.STARTED) {
            let theseKeys = key_resp_instr_main_flanker.getKeys({
              keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
              waitRelease: false
            });
            _key_resp_instr_main_flanker_allKeys = _key_resp_instr_main_flanker_allKeys.concat(theseKeys);
            if (_key_resp_instr_main_flanker_allKeys.length > 0) {
              key_resp_instr_main_flanker.keys = _key_resp_instr_main_flanker_allKeys[_key_resp_instr_main_flanker_allKeys.length - 1].name;  // just the last key pressed
              key_resp_instr_main_flanker.rt = _key_resp_instr_main_flanker_allKeys[_key_resp_instr_main_flanker_allKeys.length - 1].rt;
              key_resp_instr_main_flanker.duration = _key_resp_instr_main_flanker_allKeys[_key_resp_instr_main_flanker_allKeys.length - 1].duration;
              // a response ends the routine
              continueRoutine = false;
            }
          }
          
          // check for quit (typically the Esc key)
          if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
            return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
          }
          
          // check if the Routine should terminate
          if (!continueRoutine) {  // a component has requested a forced-end of Routine
            routineForceEnded = true;
            return Scheduler.Event.NEXT;
          }
          
          continueRoutine = false;  // reverts to True if at least one component still running
          for (const thisComponent of instr_flanker_mainComponents)
            if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
              continueRoutine = true;
              break;
            }
          
          // refresh the screen if continuing
          if (continueRoutine) {
            return Scheduler.Event.FLIP_REPEAT;
          } else {
            return Scheduler.Event.NEXT;
          }
        };
      }
      
      
function instr_flanker_mainRoutineEnd(snapshot) {
        return async function () {
          //--- Ending Routine 'instr_flanker_main' ---
          for (const thisComponent of instr_flanker_mainComponents) {
            if (typeof thisComponent.setAutoDraw === 'function') {
              thisComponent.setAutoDraw(false);
            }
          }
          psychoJS.experiment.addData('instr_flanker_main.stopped', globalClock.getTime());
          // update the trial handler
          if (currentLoop instanceof MultiStairHandler) {
            currentLoop.addResponse(key_resp_instr_main_flanker.corr, level);
          }
          psychoJS.experiment.addData('key_resp_instr_main_flanker.keys', key_resp_instr_main_flanker.keys);
          if (typeof key_resp_instr_main_flanker.keys !== 'undefined') {  // we had a response
              psychoJS.experiment.addData('key_resp_instr_main_flanker.rt', key_resp_instr_main_flanker.rt);
              psychoJS.experiment.addData('key_resp_instr_main_flanker.duration', key_resp_instr_main_flanker.duration);
              routineTimer.reset();
              }
          
          key_resp_instr_main_flanker.stop();
          // the Routine "instr_flanker_main" was not non-slip safe, so reset the non-slip timer
          routineTimer.reset();
          
          // Routines running outside a loop should always advance the datafile row
          if (currentLoop === psychoJS.experiment) {
            psychoJS.experiment.nextEntry(snapshot);
          }
          return Scheduler.Event.NEXT;
        }
      }
      
      
var saveMaxDurationReached;
var saveMaxDuration;
var saveComponents;
function saveRoutineBegin(snapshot) {
        return async function () {
          TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
          
          //--- Prepare to start Routine 'save' ---
          t = 0;
          frameN = -1;
          continueRoutine = true; // until we're told otherwise
          // keep track of whether this Routine was forcibly ended
          routineForceEnded = false;
          saveClock.reset(routineTimer.getTime());
          routineTimer.add(10.000000);
          saveMaxDurationReached = false;
          // update component parameters for each repeat
          window.saveDone = false;
          const payload = JSON.stringify({
            participant: expInfo['participant'],
            data: psychoJS.experiment._trialsData
          });
          fetch('https://script.google.com/macros/s/AKfycbz6fyiJ_CajYAZInzWyBs_lv6DcmJp8VTtX0fz11p-5tPRNlqb-fLMrxPDTfvEguiwS/exec', {
            method: 'POST',
            mode: 'no-cors',
            headers: {'Content-Type': 'text/plain'},
            body: payload
          }).then(() => { window.saveDone = true; })
            .catch(() => { window.saveDone = true; });
          psychoJS.experiment.addData('save.started', globalClock.getTime());
          saveMaxDuration = null
          // keep track of which components have finished
          saveComponents = [];
          saveComponents.push(text);
          
          for (const thisComponent of saveComponents)
            if ('status' in thisComponent)
              thisComponent.status = PsychoJS.Status.NOT_STARTED;
          return Scheduler.Event.NEXT;
        }
      }
      
      
function saveRoutineEachFrame() {
        return async function () {
          //--- Loop for each frame of Routine 'save' ---
          // get current time
          t = saveClock.getTime();
          frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
          // update/draw components on each frame
          if (window.saveDone || t > 10) { continueRoutine = false; }
          
          // *text* updates
          if (t >= 0.0 && text.status === PsychoJS.Status.NOT_STARTED) {
            // keep track of start time/frame for later
            text.tStart = t;  // (not accounting for frame time here)
            text.frameNStart = frameN;  // exact frame index
            
            text.setAutoDraw(true);
          }
          
          
          // if text is active this frame...
          if (text.status === PsychoJS.Status.STARTED) {
          }
          
          frameRemains = 0.0 + 10.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
          if (text.status === PsychoJS.Status.STARTED && t >= frameRemains) {
            // keep track of stop time/frame for later
            text.tStop = t;  // not accounting for scr refresh
            text.frameNStop = frameN;  // exact frame index
            // update status
            text.status = PsychoJS.Status.FINISHED;
            text.setAutoDraw(false);
          }
          
          // check for quit (typically the Esc key)
          if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
            return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
          }
          
          // check if the Routine should terminate
          if (!continueRoutine) {  // a component has requested a forced-end of Routine
            routineForceEnded = true;
            return Scheduler.Event.NEXT;
          }
          
          continueRoutine = false;  // reverts to True if at least one component still running
          for (const thisComponent of saveComponents)
            if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
              continueRoutine = true;
              break;
            }
          
          // refresh the screen if continuing
          if (continueRoutine && routineTimer.getTime() > 0) {
            return Scheduler.Event.FLIP_REPEAT;
          } else {
            return Scheduler.Event.NEXT;
          }
        };
      }
      
      
function saveRoutineEnd(snapshot) {
        return async function () {
          //--- Ending Routine 'save' ---
          for (const thisComponent of saveComponents) {
            if (typeof thisComponent.setAutoDraw === 'function') {
              thisComponent.setAutoDraw(false);
            }
          }
          psychoJS.experiment.addData('save.stopped', globalClock.getTime());
          if (routineForceEnded) {
              routineTimer.reset();} else if (saveMaxDurationReached) {
              saveClock.add(saveMaxDuration);
          } else {
              saveClock.add(10.000000);
          }
          // Routines running outside a loop should always advance the datafile row
          if (currentLoop === psychoJS.experiment) {
            psychoJS.experiment.nextEntry(snapshot);
          }
          return Scheduler.Event.NEXT;
        }
      }
      
      
function importConditions(currentLoop) {
        return async function () {
          psychoJS.importAttributes(currentLoop.getCurrentTrial());
          return Scheduler.Event.NEXT;
          };
      }
      
      
async function quitPsychoJS(message, isCompleted) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry();
        }
        psychoJS.window.close();
        psychoJS.quit({message: message, isCompleted: isCompleted});
        
        return Scheduler.Event.QUIT;
      }
