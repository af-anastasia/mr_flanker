#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2026.2.4),
    on Декабрь 03, 2026, at 14:30
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout, hardware
from psychopy.tools import environmenttools
from psychopy.constants import (
    NOT_STARTED, STARTED, PLAYING, PAUSED, STOPPED, STOPPING, FINISHED, PRESSED, 
    RELEASED, FOREVER, priority
)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

from psychopy.hardware import keyboard

# --- Setup global variables (available in all functions) ---
# create a device manager to handle hardware (keyboards, mice, mirophones, speakers, etc.)
deviceManager = hardware.DeviceManager()
# ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# store info about the experiment session
psychopyVersion = '2026.2.4'
expName = 'rotation_flanker'  # from the Builder filename that created this script
expVersion = ''
# a list of functions to run when the experiment ends (starts off blank)
runAtExit = []
# information about this experiment
expInfo = {
    'participant': f"{randint(0, 999999):06.0f}",
    'session': '001',
    'date|hid': data.getDateStr(),
    'expName|hid': expName,
    'expVersion|hid': expVersion,
    'psychopyVersion|hid': psychopyVersion,
}

# --- Define some variables which will change depending on pilot mode ---
'''
To run in pilot mode, either use the run/pilot toggle in Builder, Coder and Runner, 
or run the experiment with `--pilot` as an argument. To change what pilot 
#mode does, check out the 'Pilot mode' tab in preferences.
'''
# work out from system args whether we are running in pilot mode
PILOTING = core.setPilotModeFromArgs()
# start off with values from experiment settings
_fullScr = True
_winSize = (1024, 768)
# if in pilot mode, apply overrides according to preferences
if PILOTING:
    # force windowed mode
    if prefs.piloting['forceWindowed']:
        _fullScr = False
        # set window size
        _winSize = prefs.piloting['forcedWindowSize']
    # replace default participant ID
    if prefs.piloting['replaceParticipantID']:
        expInfo['participant'] = 'pilot'

def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # show participant info dialog
    dlg = gui.DlgFromDict(
        dictionary=expInfo, sortKeys=False, title=expName, alwaysOnTop=True
    )
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    # remove dialog-specific syntax from expInfo
    for key, val in expInfo.copy().items():
        newKey, _ = data.utils.parsePipeSyntax(key)
        expInfo[newKey] = expInfo.pop(key)
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = 'data/' + expInfo['participant'] + '_' + expName + '_' + expInfo['date']
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version=expVersion,
        extraInfo=expInfo, runtimeInfo=None,
        originPath='C:\\Users\\Пользователь\\Documents\\mr_flanker\\rotation_flanker_lastrun.py',
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    # store pilot mode in data file
    thisExp.addData('piloting', PILOTING, priority=priority.LOW)
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # set how much information should be printed to the console / app
    if PILOTING:
        logging.console.setLevel(
            prefs.piloting['pilotConsoleLoggingLevel']
        )
    else:
        logging.console.setLevel('warning')
    # save a log file for detail verbose info
    logFile = logging.LogFile(filename+'.log')
    if PILOTING:
        logFile.setLevel(
            prefs.piloting['pilotLoggingLevel']
        )
    else:
        logFile.setLevel(
            logging.getLevel('info')
        )
    
    return logFile


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if PILOTING:
        logging.debug('Fullscreen settings ignored as running in pilot mode.')
    
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=_winSize, fullscr=_fullScr, screen=0,
            winType='pyglet', allowGUI=False, allowStencil=False,
            monitor='testMonitor', color=[0,0,0], colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units='height',
            checkTiming=False  # we're going to do this ourselves in a moment
        )
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = [0,0,0]
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = 'height'
    if expInfo is not None:
        # get/measure frame rate if not already in expInfo
        if win._monitorFrameRate is None:
            win._monitorFrameRate = win.getActualFrameRate(infoMsg='Attempting to measure frame rate of screen, please wait...')
        expInfo['frameRate'] = win._monitorFrameRate
    win.hideMessage()
    if PILOTING:
        # show a visual indicator if we're in piloting mode
        if prefs.piloting['showPilotingIndicator']:
            win.showPilotingIndicator()
        # always show the mouse in piloting mode
        if prefs.piloting['forceMouseVisible']:
            win.mouseVisible = True
    
    return win


def setupDevices(expInfo, thisExp, win):
    """
    Setup whatever devices are available (mouse, keyboard, speaker, eyetracker, etc.) and add them to 
    the device manager (deviceManager)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    bool
        True if completed successfully.
    """
    # --- Setup input devices ---
    ioConfig = {}
    ioSession = ioServer = eyetracker = None
    
    # store ioServer object in the device manager
    deviceManager.ioServer = ioServer
    
    # create a default keyboard (e.g. to check for escape)
    if deviceManager.getDevice('defaultKeyboard') is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='ptb'
        )
    # return True if completed successfully
    return True

def pauseExperiment(thisExp, win=None, timers=[], currentRoutine=None):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    currentRoutine : psychopy.data.Routine
        Current Routine we are in at time of pausing, if any. This object tells PsychoPy what Components to pause/play/dispatch.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # start a timer to figure out how long we're paused for
    pauseTimer = core.Clock()
    # pause any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.pause()
    # make sure we have a keyboard
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        defaultKeyboard = deviceManager.addKeyboard(
            deviceClass='keyboard',
            deviceName='defaultKeyboard',
            backend='PsychToolbox',
        )
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win)
        # dispatch messages on response components
        if currentRoutine is not None:
            for comp in currentRoutine.getDispatchComponents():
                comp.device.dispatchMessages()
        # sleep 1ms so other threads can execute
        clock.time.sleep(0.001)
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, win=win)
    # resume any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.play()
    # reset any timers
    for timer in timers:
        timer.addTime(-pauseTimer.getTime())


def run(expInfo, thisExp, win, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # mark experiment as started
    thisExp.status = STARTED
    # update experiment info
    expInfo['date'] = data.getDateStr()
    expInfo['expName'] = expName
    expInfo['expVersion'] = expVersion
    expInfo['psychopyVersion'] = psychopyVersion
    # make sure window is set to foreground to prevent losing focus
    win.winHandle.activate()
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = deviceManager.ioServer
    # get/create a default keyboard (e.g. to check for escape)
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='PsychToolbox'
        )
    eyetracker = deviceManager.getDevice('eyetracker')
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "rotation_instr" ---
    instruction_rotation = visual.TextStim(win=win, name='instruction_rotation',
        text='В этом задании вам будут показаны две объёмные фигуры, расположенные рядом. Они составлены из кубиков.\n\nИногда это одна и та же фигура, но одна из них повёрнута на некоторый угол. Иногда это зеркальные отражения друг друга: такие фигуры нельзя совместить, сколько их ни поворачивай (как левая и правая рука) .\n\nВаша задача: как можно быстрее и точнее определить, одна и та же это фигура или зеркальные отражения.\n\n\nВо время тренировочных проб вам будет показана обратная связь (верно / неверно)\n\n\nЕсли это одна и та же фигура, нажмите клавишу ВЛЕВО \n\n\nЕсли это зеркальные отражения, нажмите клавишу ВПРАВО\n\n\nНажмите на ПРОБЕЛ, чтобы начать тренировку',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    skip_instr_rotation = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "fix" ---
    fixation = visual.TextStim(win=win, name='fixation',
        text='+',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "training_rotation" ---
    train_stimuli_rotation = visual.ImageStim(
        win=win,
        name='train_stimuli_rotation', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0), draggable=False, size=(0.8, 0.5),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=0.0)
    key_resp_training_rot = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "feedback_training_rotation" ---
    # Run 'Begin Experiment' code from code
    fb_train_rot = ""
    training_feedback_rot = visual.TextStim(win=win, name='training_feedback_rot',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "main_rotation_instr" ---
    main_instr_rot = visual.TextStim(win=win, name='main_instr_rot',
        text='Тренировка закончена\n\nСейчас мы перейдем к основной части эксперимента. Обратной связи после проб здесь уже не будет\n\nНажмните ПРОБЕЛ, чтобы продолжить',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    key_resp_instr_main_rotation = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "fix" ---
    fixation = visual.TextStim(win=win, name='fixation',
        text='+',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "main_rotation" ---
    main_stimuli_rotation = visual.ImageStim(
        win=win,
        name='main_stimuli_rotation', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0), draggable=False, size=(0.8, 0.5),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=0.0)
    key_resp_main_rot = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "instr_flanker" ---
    text_instr_flanker = visual.TextStim(win=win, name='text_instr_flanker',
        text='Отлично! С этим заданием закончили! Перейдем к последнему заданию\n\nВам будет показан ряд стрелок. Нажимайте левую клавишу, если центральная стрелка смотрит влево, и правую, если вправо. Остальные стрелки игнорируйте. Отвечайте как можно быстрее и точнее\n\nСначала вам предстоит пройти небольшую тренировку. Во время тренировки вам будет показана обратная связь\n\nНажмите ПРОБЕЛ, чтобы начать',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    key_resp_instr = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "fix" ---
    fixation = visual.TextStim(win=win, name='fixation',
        text='+',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "train_flanker" ---
    flanker_training = visual.TextStim(win=win, name='flanker_training',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.07, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    key_resp_training_flanker = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "feedback_flanker" ---
    # Run 'Begin Experiment' code from code_3
    fb_train_flan = ""
    flanker_training_feedback = visual.TextStim(win=win, name='flanker_training_feedback',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "instr_flanker_main" ---
    instr_flankr_main = visual.TextStim(win=win, name='instr_flankr_main',
        text='Тренировка закончена\n\nСейчас мы перейдем к основной части эксперимента. Обратной связи (верно/неверно) больше не будет\n\nНажмните ПРОБЕЛ, чтобы продолжить',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    key_resp_instr_main_flanker = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "fix" ---
    fixation = visual.TextStim(win=win, name='fixation',
        text='+',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "train_flanker" ---
    flanker_training = visual.TextStim(win=win, name='flanker_training',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.07, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    key_resp_training_flanker = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "save" ---
    text = visual.TextStim(win=win, name='text',
        text='Сохраняем данные, не закрывайте страницу…',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # create some handy timers
    
    # global clock to track the time since experiment started
    if globalClock is None:
        # create a clock if not given one
        globalClock = core.Clock()
    if isinstance(globalClock, str):
        # if given a string, make a clock accoridng to it
        if globalClock == 'float':
            # get timestamps as a simple value
            globalClock = core.Clock(format='float')
        elif globalClock == 'iso':
            # get timestamps in ISO format
            globalClock = core.Clock(format='%Y-%m-%d_%H:%M:%S.%f%z')
        else:
            # get timestamps in a custom format
            globalClock = core.Clock(format=globalClock)
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    if eyetracker is not None:
        eyetracker.enableEventReporting()
    # routine timer to track time remaining of each (possibly non-slip) routine
    routineTimer = core.Clock()
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(
        format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6
    )
    
    # --- Prepare to start Routine "rotation_instr" ---
    # create an object to store info about Routine rotation_instr
    rotation_instr = data.Routine(
        name='rotation_instr',
        components=[instruction_rotation, skip_instr_rotation],
    )
    rotation_instr.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for skip_instr_rotation
    skip_instr_rotation.keys = []
    skip_instr_rotation.rt = []
    _skip_instr_rotation_allKeys = []
    # store start times for rotation_instr
    rotation_instr.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    rotation_instr.tStart = globalClock.getTime(format='float')
    rotation_instr.status = STARTED
    thisExp.addData('rotation_instr.started', rotation_instr.tStart)
    rotation_instr.maxDuration = None
    # keep track of which components have finished
    rotation_instrComponents = rotation_instr.components
    for thisComponent in rotation_instr.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "rotation_instr" ---
    thisExp.currentRoutine = rotation_instr
    rotation_instr.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *instruction_rotation* updates
        
        # if instruction_rotation is starting this frame...
        if instruction_rotation.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instruction_rotation.frameNStart = frameN  # exact frame index
            instruction_rotation.tStart = t  # local t and not account for scr refresh
            instruction_rotation.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instruction_rotation, 'tStartRefresh')  # time at next scr refresh
            # update status
            instruction_rotation.status = STARTED
            instruction_rotation.setAutoDraw(True)
        
        # if instruction_rotation is active this frame...
        if instruction_rotation.status == STARTED:
            # update params
            pass
        
        # *skip_instr_rotation* updates
        waitOnFlip = False
        
        # if skip_instr_rotation is starting this frame...
        if skip_instr_rotation.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            skip_instr_rotation.frameNStart = frameN  # exact frame index
            skip_instr_rotation.tStart = t  # local t and not account for scr refresh
            skip_instr_rotation.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(skip_instr_rotation, 'tStartRefresh')  # time at next scr refresh
            # update status
            skip_instr_rotation.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(skip_instr_rotation.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(skip_instr_rotation.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if skip_instr_rotation.status == STARTED and not waitOnFlip:
            theseKeys = skip_instr_rotation.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _skip_instr_rotation_allKeys.extend(theseKeys)
            if len(_skip_instr_rotation_allKeys):
                skip_instr_rotation.keys = _skip_instr_rotation_allKeys[-1].name  # just the last key pressed
                skip_instr_rotation.rt = _skip_instr_rotation_allKeys[-1].rt
                skip_instr_rotation.duration = _skip_instr_rotation_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=rotation_instr,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            rotation_instr.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if rotation_instr.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in rotation_instr.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "rotation_instr" ---
    for thisComponent in rotation_instr.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for rotation_instr
    rotation_instr.tStop = globalClock.getTime(format='float')
    rotation_instr.tStopRefresh = tThisFlipGlobal
    thisExp.addData('rotation_instr.stopped', rotation_instr.tStop)
    # check responses
    if skip_instr_rotation.keys in ['', [], None]:  # No response was made
        skip_instr_rotation.keys = None
    thisExp.addData('skip_instr_rotation.keys',skip_instr_rotation.keys)
    if skip_instr_rotation.keys != None:  # we had a response
        thisExp.addData('skip_instr_rotation.rt', skip_instr_rotation.rt)
        thisExp.addData('skip_instr_rotation.duration', skip_instr_rotation.duration)
    thisExp.nextEntry()
    # the Routine "rotation_instr" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials_training_rotation = data.TrialHandler2(
        name='trials_training_rotation',
        nReps=1, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('train_stimuli.csv'), 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(trials_training_rotation)  # add the loop to the experiment
    thisTrials_training_rotation = trials_training_rotation.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrials_training_rotation.rgb)
    if thisTrials_training_rotation != None:
        for paramName in thisTrials_training_rotation:
            globals()[paramName] = thisTrials_training_rotation[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrials_training_rotation in trials_training_rotation:
        trials_training_rotation.status = STARTED
        if hasattr(thisTrials_training_rotation, 'status'):
            thisTrials_training_rotation.status = STARTED
        currentLoop = trials_training_rotation
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrials_training_rotation.rgb)
        if thisTrials_training_rotation != None:
            for paramName in thisTrials_training_rotation:
                globals()[paramName] = thisTrials_training_rotation[paramName]
        
        # --- Prepare to start Routine "fix" ---
        # create an object to store info about Routine fix
        fix = data.Routine(
            name='fix',
            components=[fixation],
        )
        fix.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # store start times for fix
        fix.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        fix.tStart = globalClock.getTime(format='float')
        fix.status = STARTED
        thisExp.addData('fix.started', fix.tStart)
        fix.maxDuration = None
        # keep track of which components have finished
        fixComponents = fix.components
        for thisComponent in fix.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fix" ---
        thisExp.currentRoutine = fix
        fix.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrials_training_rotation, 'status') and thisTrials_training_rotation.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fixation* updates
            
            # if fixation is starting this frame...
            if fixation.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fixation.frameNStart = frameN  # exact frame index
                fixation.tStart = t  # local t and not account for scr refresh
                fixation.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixation, 'tStartRefresh')  # time at next scr refresh
                # update status
                fixation.status = STARTED
                fixation.setAutoDraw(True)
            
            # if fixation is active this frame...
            if fixation.status == STARTED:
                # update params
                pass
            
            # if fixation is stopping this frame...
            if fixation.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixation.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    fixation.tStop = t  # not accounting for scr refresh
                    fixation.tStopRefresh = tThisFlipGlobal  # on global time
                    fixation.frameNStop = frameN  # exact frame index
                    # update status
                    fixation.status = FINISHED
                    fixation.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=fix,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                fix.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if fix.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in fix.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fix" ---
        for thisComponent in fix.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for fix
        fix.tStop = globalClock.getTime(format='float')
        fix.tStopRefresh = tThisFlipGlobal
        thisExp.addData('fix.stopped', fix.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if fix.maxDurationReached:
            routineTimer.addTime(-fix.maxDuration)
        elif fix.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        
        # --- Prepare to start Routine "training_rotation" ---
        # create an object to store info about Routine training_rotation
        training_rotation = data.Routine(
            name='training_rotation',
            components=[train_stimuli_rotation, key_resp_training_rot],
        )
        training_rotation.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        train_stimuli_rotation.setImage(stim_pic_train)
        # create starting attributes for key_resp_training_rot
        key_resp_training_rot.keys = []
        key_resp_training_rot.rt = []
        _key_resp_training_rot_allKeys = []
        # store start times for training_rotation
        training_rotation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        training_rotation.tStart = globalClock.getTime(format='float')
        training_rotation.status = STARTED
        thisExp.addData('training_rotation.started', training_rotation.tStart)
        training_rotation.maxDuration = None
        # keep track of which components have finished
        training_rotationComponents = training_rotation.components
        for thisComponent in training_rotation.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "training_rotation" ---
        thisExp.currentRoutine = training_rotation
        training_rotation.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 10.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrials_training_rotation, 'status') and thisTrials_training_rotation.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *train_stimuli_rotation* updates
            
            # if train_stimuli_rotation is starting this frame...
            if train_stimuli_rotation.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                train_stimuli_rotation.frameNStart = frameN  # exact frame index
                train_stimuli_rotation.tStart = t  # local t and not account for scr refresh
                train_stimuli_rotation.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(train_stimuli_rotation, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'train_stimuli_rotation.started')
                # update status
                train_stimuli_rotation.status = STARTED
                train_stimuli_rotation.setAutoDraw(True)
            
            # if train_stimuli_rotation is active this frame...
            if train_stimuli_rotation.status == STARTED:
                # update params
                pass
            
            # if train_stimuli_rotation is stopping this frame...
            if train_stimuli_rotation.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > train_stimuli_rotation.tStartRefresh + 10.0-frameTolerance:
                    # keep track of stop time/frame for later
                    train_stimuli_rotation.tStop = t  # not accounting for scr refresh
                    train_stimuli_rotation.tStopRefresh = tThisFlipGlobal  # on global time
                    train_stimuli_rotation.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'train_stimuli_rotation.stopped')
                    # update status
                    train_stimuli_rotation.status = FINISHED
                    train_stimuli_rotation.setAutoDraw(False)
            
            # *key_resp_training_rot* updates
            waitOnFlip = False
            
            # if key_resp_training_rot is starting this frame...
            if key_resp_training_rot.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                key_resp_training_rot.frameNStart = frameN  # exact frame index
                key_resp_training_rot.tStart = t  # local t and not account for scr refresh
                key_resp_training_rot.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(key_resp_training_rot, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'key_resp_training_rot.started')
                # update status
                key_resp_training_rot.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(key_resp_training_rot.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(key_resp_training_rot.clearEvents, eventType='keyboard')  # clear events on next screen flip
            
            # if key_resp_training_rot is stopping this frame...
            if key_resp_training_rot.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > key_resp_training_rot.tStartRefresh + 10-frameTolerance:
                    # keep track of stop time/frame for later
                    key_resp_training_rot.tStop = t  # not accounting for scr refresh
                    key_resp_training_rot.tStopRefresh = tThisFlipGlobal  # on global time
                    key_resp_training_rot.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'key_resp_training_rot.stopped')
                    # update status
                    key_resp_training_rot.status = FINISHED
                    key_resp_training_rot.status = FINISHED
            if key_resp_training_rot.status == STARTED and not waitOnFlip:
                theseKeys = key_resp_training_rot.getKeys(keyList=['left','right'], ignoreKeys=["escape"], waitRelease=False)
                _key_resp_training_rot_allKeys.extend(theseKeys)
                if len(_key_resp_training_rot_allKeys):
                    key_resp_training_rot.keys = _key_resp_training_rot_allKeys[-1].name  # just the last key pressed
                    key_resp_training_rot.rt = _key_resp_training_rot_allKeys[-1].rt
                    key_resp_training_rot.duration = _key_resp_training_rot_allKeys[-1].duration
                    # was this correct?
                    if (key_resp_training_rot.keys == str(corr_train)) or (key_resp_training_rot.keys == corr_train):
                        key_resp_training_rot.corr = 1
                    else:
                        key_resp_training_rot.corr = 0
                    # a response ends the routine
                    continueRoutine = False
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=training_rotation,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                training_rotation.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if training_rotation.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in training_rotation.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "training_rotation" ---
        for thisComponent in training_rotation.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for training_rotation
        training_rotation.tStop = globalClock.getTime(format='float')
        training_rotation.tStopRefresh = tThisFlipGlobal
        thisExp.addData('training_rotation.stopped', training_rotation.tStop)
        # check responses
        if key_resp_training_rot.keys in ['', [], None]:  # No response was made
            key_resp_training_rot.keys = None
            # was no response the correct answer?!
            if str(corr_train).lower() == 'none':
               key_resp_training_rot.corr = 1;  # correct non-response
            else:
               key_resp_training_rot.corr = 0;  # failed to respond (incorrectly)
        # store data for trials_training_rotation (TrialHandler)
        trials_training_rotation.addData('key_resp_training_rot.keys',key_resp_training_rot.keys)
        trials_training_rotation.addData('key_resp_training_rot.corr', key_resp_training_rot.corr)
        if key_resp_training_rot.keys != None:  # we had a response
            trials_training_rotation.addData('key_resp_training_rot.rt', key_resp_training_rot.rt)
            trials_training_rotation.addData('key_resp_training_rot.duration', key_resp_training_rot.duration)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if training_rotation.maxDurationReached:
            routineTimer.addTime(-training_rotation.maxDuration)
        elif training_rotation.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-10.000000)
        
        # --- Prepare to start Routine "feedback_training_rotation" ---
        # create an object to store info about Routine feedback_training_rotation
        feedback_training_rotation = data.Routine(
            name='feedback_training_rotation',
            components=[training_feedback_rot],
        )
        feedback_training_rotation.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from code
        if key_resp_training_rot.keys:
            if key_resp_training_rot.corr:
                fb_train_rot = "Верно"
            else:
                fb_train_rot = "Неверно"
        training_feedback_rot.setText(fb_train_rot)
        # store start times for feedback_training_rotation
        feedback_training_rotation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        feedback_training_rotation.tStart = globalClock.getTime(format='float')
        feedback_training_rotation.status = STARTED
        thisExp.addData('feedback_training_rotation.started', feedback_training_rotation.tStart)
        feedback_training_rotation.maxDuration = None
        # keep track of which components have finished
        feedback_training_rotationComponents = feedback_training_rotation.components
        for thisComponent in feedback_training_rotation.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "feedback_training_rotation" ---
        thisExp.currentRoutine = feedback_training_rotation
        feedback_training_rotation.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrials_training_rotation, 'status') and thisTrials_training_rotation.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *training_feedback_rot* updates
            
            # if training_feedback_rot is starting this frame...
            if training_feedback_rot.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                training_feedback_rot.frameNStart = frameN  # exact frame index
                training_feedback_rot.tStart = t  # local t and not account for scr refresh
                training_feedback_rot.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(training_feedback_rot, 'tStartRefresh')  # time at next scr refresh
                # update status
                training_feedback_rot.status = STARTED
                training_feedback_rot.setAutoDraw(True)
            
            # if training_feedback_rot is active this frame...
            if training_feedback_rot.status == STARTED:
                # update params
                pass
            
            # if training_feedback_rot is stopping this frame...
            if training_feedback_rot.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > training_feedback_rot.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    training_feedback_rot.tStop = t  # not accounting for scr refresh
                    training_feedback_rot.tStopRefresh = tThisFlipGlobal  # on global time
                    training_feedback_rot.frameNStop = frameN  # exact frame index
                    # update status
                    training_feedback_rot.status = FINISHED
                    training_feedback_rot.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=feedback_training_rotation,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                feedback_training_rotation.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if feedback_training_rotation.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in feedback_training_rotation.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "feedback_training_rotation" ---
        for thisComponent in feedback_training_rotation.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for feedback_training_rotation
        feedback_training_rotation.tStop = globalClock.getTime(format='float')
        feedback_training_rotation.tStopRefresh = tThisFlipGlobal
        thisExp.addData('feedback_training_rotation.stopped', feedback_training_rotation.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if feedback_training_rotation.maxDurationReached:
            routineTimer.addTime(-feedback_training_rotation.maxDuration)
        elif feedback_training_rotation.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        # mark thisTrials_training_rotation as finished
        if hasattr(thisTrials_training_rotation, 'status'):
            thisTrials_training_rotation.status = FINISHED
        # if awaiting a pause, pause now
        if trials_training_rotation.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            trials_training_rotation.status = STARTED
        thisExp.nextEntry()
        
    # completed 1 repeats of 'trials_training_rotation'
    trials_training_rotation.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "main_rotation_instr" ---
    # create an object to store info about Routine main_rotation_instr
    main_rotation_instr = data.Routine(
        name='main_rotation_instr',
        components=[main_instr_rot, key_resp_instr_main_rotation],
    )
    main_rotation_instr.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for key_resp_instr_main_rotation
    key_resp_instr_main_rotation.keys = []
    key_resp_instr_main_rotation.rt = []
    _key_resp_instr_main_rotation_allKeys = []
    # store start times for main_rotation_instr
    main_rotation_instr.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    main_rotation_instr.tStart = globalClock.getTime(format='float')
    main_rotation_instr.status = STARTED
    thisExp.addData('main_rotation_instr.started', main_rotation_instr.tStart)
    main_rotation_instr.maxDuration = None
    # keep track of which components have finished
    main_rotation_instrComponents = main_rotation_instr.components
    for thisComponent in main_rotation_instr.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "main_rotation_instr" ---
    thisExp.currentRoutine = main_rotation_instr
    main_rotation_instr.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *main_instr_rot* updates
        
        # if main_instr_rot is starting this frame...
        if main_instr_rot.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            main_instr_rot.frameNStart = frameN  # exact frame index
            main_instr_rot.tStart = t  # local t and not account for scr refresh
            main_instr_rot.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(main_instr_rot, 'tStartRefresh')  # time at next scr refresh
            # update status
            main_instr_rot.status = STARTED
            main_instr_rot.setAutoDraw(True)
        
        # if main_instr_rot is active this frame...
        if main_instr_rot.status == STARTED:
            # update params
            pass
        
        # *key_resp_instr_main_rotation* updates
        waitOnFlip = False
        
        # if key_resp_instr_main_rotation is starting this frame...
        if key_resp_instr_main_rotation.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp_instr_main_rotation.frameNStart = frameN  # exact frame index
            key_resp_instr_main_rotation.tStart = t  # local t and not account for scr refresh
            key_resp_instr_main_rotation.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp_instr_main_rotation, 'tStartRefresh')  # time at next scr refresh
            # update status
            key_resp_instr_main_rotation.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp_instr_main_rotation.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp_instr_main_rotation.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp_instr_main_rotation.status == STARTED and not waitOnFlip:
            theseKeys = key_resp_instr_main_rotation.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_instr_main_rotation_allKeys.extend(theseKeys)
            if len(_key_resp_instr_main_rotation_allKeys):
                key_resp_instr_main_rotation.keys = _key_resp_instr_main_rotation_allKeys[-1].name  # just the last key pressed
                key_resp_instr_main_rotation.rt = _key_resp_instr_main_rotation_allKeys[-1].rt
                key_resp_instr_main_rotation.duration = _key_resp_instr_main_rotation_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=main_rotation_instr,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            main_rotation_instr.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if main_rotation_instr.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in main_rotation_instr.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "main_rotation_instr" ---
    for thisComponent in main_rotation_instr.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for main_rotation_instr
    main_rotation_instr.tStop = globalClock.getTime(format='float')
    main_rotation_instr.tStopRefresh = tThisFlipGlobal
    thisExp.addData('main_rotation_instr.stopped', main_rotation_instr.tStop)
    # check responses
    if key_resp_instr_main_rotation.keys in ['', [], None]:  # No response was made
        key_resp_instr_main_rotation.keys = None
    thisExp.addData('key_resp_instr_main_rotation.keys',key_resp_instr_main_rotation.keys)
    if key_resp_instr_main_rotation.keys != None:  # we had a response
        thisExp.addData('key_resp_instr_main_rotation.rt', key_resp_instr_main_rotation.rt)
        thisExp.addData('key_resp_instr_main_rotation.duration', key_resp_instr_main_rotation.duration)
    thisExp.nextEntry()
    # the Routine "main_rotation_instr" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials_main_rotation = data.TrialHandler2(
        name='trials_main_rotation',
        nReps=1, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('main_stimuli.csv'), 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(trials_main_rotation)  # add the loop to the experiment
    thisTrials_main_rotation = trials_main_rotation.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrials_main_rotation.rgb)
    if thisTrials_main_rotation != None:
        for paramName in thisTrials_main_rotation:
            globals()[paramName] = thisTrials_main_rotation[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrials_main_rotation in trials_main_rotation:
        trials_main_rotation.status = STARTED
        if hasattr(thisTrials_main_rotation, 'status'):
            thisTrials_main_rotation.status = STARTED
        currentLoop = trials_main_rotation
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrials_main_rotation.rgb)
        if thisTrials_main_rotation != None:
            for paramName in thisTrials_main_rotation:
                globals()[paramName] = thisTrials_main_rotation[paramName]
        
        # --- Prepare to start Routine "fix" ---
        # create an object to store info about Routine fix
        fix = data.Routine(
            name='fix',
            components=[fixation],
        )
        fix.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # store start times for fix
        fix.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        fix.tStart = globalClock.getTime(format='float')
        fix.status = STARTED
        thisExp.addData('fix.started', fix.tStart)
        fix.maxDuration = None
        # keep track of which components have finished
        fixComponents = fix.components
        for thisComponent in fix.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fix" ---
        thisExp.currentRoutine = fix
        fix.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrials_main_rotation, 'status') and thisTrials_main_rotation.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fixation* updates
            
            # if fixation is starting this frame...
            if fixation.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fixation.frameNStart = frameN  # exact frame index
                fixation.tStart = t  # local t and not account for scr refresh
                fixation.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixation, 'tStartRefresh')  # time at next scr refresh
                # update status
                fixation.status = STARTED
                fixation.setAutoDraw(True)
            
            # if fixation is active this frame...
            if fixation.status == STARTED:
                # update params
                pass
            
            # if fixation is stopping this frame...
            if fixation.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixation.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    fixation.tStop = t  # not accounting for scr refresh
                    fixation.tStopRefresh = tThisFlipGlobal  # on global time
                    fixation.frameNStop = frameN  # exact frame index
                    # update status
                    fixation.status = FINISHED
                    fixation.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=fix,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                fix.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if fix.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in fix.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fix" ---
        for thisComponent in fix.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for fix
        fix.tStop = globalClock.getTime(format='float')
        fix.tStopRefresh = tThisFlipGlobal
        thisExp.addData('fix.stopped', fix.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if fix.maxDurationReached:
            routineTimer.addTime(-fix.maxDuration)
        elif fix.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        
        # --- Prepare to start Routine "main_rotation" ---
        # create an object to store info about Routine main_rotation
        main_rotation = data.Routine(
            name='main_rotation',
            components=[main_stimuli_rotation, key_resp_main_rot],
        )
        main_rotation.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # create starting attributes for key_resp_main_rot
        key_resp_main_rot.keys = []
        key_resp_main_rot.rt = []
        _key_resp_main_rot_allKeys = []
        # store start times for main_rotation
        main_rotation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        main_rotation.tStart = globalClock.getTime(format='float')
        main_rotation.status = STARTED
        thisExp.addData('main_rotation.started', main_rotation.tStart)
        main_rotation.maxDuration = None
        # keep track of which components have finished
        main_rotationComponents = main_rotation.components
        for thisComponent in main_rotation.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "main_rotation" ---
        thisExp.currentRoutine = main_rotation
        main_rotation.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 5.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrials_main_rotation, 'status') and thisTrials_main_rotation.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *main_stimuli_rotation* updates
            
            # if main_stimuli_rotation is starting this frame...
            if main_stimuli_rotation.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                main_stimuli_rotation.frameNStart = frameN  # exact frame index
                main_stimuli_rotation.tStart = t  # local t and not account for scr refresh
                main_stimuli_rotation.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(main_stimuli_rotation, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'main_stimuli_rotation.started')
                # update status
                main_stimuli_rotation.status = STARTED
                main_stimuli_rotation.setAutoDraw(True)
            
            # if main_stimuli_rotation is active this frame...
            if main_stimuli_rotation.status == STARTED:
                # update params
                main_stimuli_rotation.setImage(stim_pic, log=False)
            
            # if main_stimuli_rotation is stopping this frame...
            if main_stimuli_rotation.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > main_stimuli_rotation.tStartRefresh + 5.0-frameTolerance:
                    # keep track of stop time/frame for later
                    main_stimuli_rotation.tStop = t  # not accounting for scr refresh
                    main_stimuli_rotation.tStopRefresh = tThisFlipGlobal  # on global time
                    main_stimuli_rotation.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'main_stimuli_rotation.stopped')
                    # update status
                    main_stimuli_rotation.status = FINISHED
                    main_stimuli_rotation.setAutoDraw(False)
            
            # *key_resp_main_rot* updates
            waitOnFlip = False
            
            # if key_resp_main_rot is starting this frame...
            if key_resp_main_rot.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                key_resp_main_rot.frameNStart = frameN  # exact frame index
                key_resp_main_rot.tStart = t  # local t and not account for scr refresh
                key_resp_main_rot.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(key_resp_main_rot, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'key_resp_main_rot.started')
                # update status
                key_resp_main_rot.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(key_resp_main_rot.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(key_resp_main_rot.clearEvents, eventType='keyboard')  # clear events on next screen flip
            
            # if key_resp_main_rot is stopping this frame...
            if key_resp_main_rot.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > key_resp_main_rot.tStartRefresh + 5-frameTolerance:
                    # keep track of stop time/frame for later
                    key_resp_main_rot.tStop = t  # not accounting for scr refresh
                    key_resp_main_rot.tStopRefresh = tThisFlipGlobal  # on global time
                    key_resp_main_rot.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'key_resp_main_rot.stopped')
                    # update status
                    key_resp_main_rot.status = FINISHED
                    key_resp_main_rot.status = FINISHED
            if key_resp_main_rot.status == STARTED and not waitOnFlip:
                theseKeys = key_resp_main_rot.getKeys(keyList=['left','right'], ignoreKeys=["escape"], waitRelease=False)
                _key_resp_main_rot_allKeys.extend(theseKeys)
                if len(_key_resp_main_rot_allKeys):
                    key_resp_main_rot.keys = _key_resp_main_rot_allKeys[-1].name  # just the last key pressed
                    key_resp_main_rot.rt = _key_resp_main_rot_allKeys[-1].rt
                    key_resp_main_rot.duration = _key_resp_main_rot_allKeys[-1].duration
                    # was this correct?
                    if (key_resp_main_rot.keys == str(corr)) or (key_resp_main_rot.keys == corr):
                        key_resp_main_rot.corr = 1
                    else:
                        key_resp_main_rot.corr = 0
                    # a response ends the routine
                    continueRoutine = False
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=main_rotation,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                main_rotation.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if main_rotation.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in main_rotation.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "main_rotation" ---
        for thisComponent in main_rotation.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for main_rotation
        main_rotation.tStop = globalClock.getTime(format='float')
        main_rotation.tStopRefresh = tThisFlipGlobal
        thisExp.addData('main_rotation.stopped', main_rotation.tStop)
        # check responses
        if key_resp_main_rot.keys in ['', [], None]:  # No response was made
            key_resp_main_rot.keys = None
            # was no response the correct answer?!
            if str(corr).lower() == 'none':
               key_resp_main_rot.corr = 1;  # correct non-response
            else:
               key_resp_main_rot.corr = 0;  # failed to respond (incorrectly)
        # store data for trials_main_rotation (TrialHandler)
        trials_main_rotation.addData('key_resp_main_rot.keys',key_resp_main_rot.keys)
        trials_main_rotation.addData('key_resp_main_rot.corr', key_resp_main_rot.corr)
        if key_resp_main_rot.keys != None:  # we had a response
            trials_main_rotation.addData('key_resp_main_rot.rt', key_resp_main_rot.rt)
            trials_main_rotation.addData('key_resp_main_rot.duration', key_resp_main_rot.duration)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if main_rotation.maxDurationReached:
            routineTimer.addTime(-main_rotation.maxDuration)
        elif main_rotation.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-5.000000)
        # mark thisTrials_main_rotation as finished
        if hasattr(thisTrials_main_rotation, 'status'):
            thisTrials_main_rotation.status = FINISHED
        # if awaiting a pause, pause now
        if trials_main_rotation.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            trials_main_rotation.status = STARTED
        thisExp.nextEntry()
        
    # completed 1 repeats of 'trials_main_rotation'
    trials_main_rotation.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "instr_flanker" ---
    # create an object to store info about Routine instr_flanker
    instr_flanker = data.Routine(
        name='instr_flanker',
        components=[text_instr_flanker, key_resp_instr],
    )
    instr_flanker.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for key_resp_instr
    key_resp_instr.keys = []
    key_resp_instr.rt = []
    _key_resp_instr_allKeys = []
    # store start times for instr_flanker
    instr_flanker.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    instr_flanker.tStart = globalClock.getTime(format='float')
    instr_flanker.status = STARTED
    thisExp.addData('instr_flanker.started', instr_flanker.tStart)
    instr_flanker.maxDuration = None
    # keep track of which components have finished
    instr_flankerComponents = instr_flanker.components
    for thisComponent in instr_flanker.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "instr_flanker" ---
    thisExp.currentRoutine = instr_flanker
    instr_flanker.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_instr_flanker* updates
        
        # if text_instr_flanker is starting this frame...
        if text_instr_flanker.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_instr_flanker.frameNStart = frameN  # exact frame index
            text_instr_flanker.tStart = t  # local t and not account for scr refresh
            text_instr_flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_instr_flanker, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_instr_flanker.started')
            # update status
            text_instr_flanker.status = STARTED
            text_instr_flanker.setAutoDraw(True)
        
        # if text_instr_flanker is active this frame...
        if text_instr_flanker.status == STARTED:
            # update params
            pass
        
        # *key_resp_instr* updates
        waitOnFlip = False
        
        # if key_resp_instr is starting this frame...
        if key_resp_instr.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp_instr.frameNStart = frameN  # exact frame index
            key_resp_instr.tStart = t  # local t and not account for scr refresh
            key_resp_instr.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp_instr, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'key_resp_instr.started')
            # update status
            key_resp_instr.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp_instr.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp_instr.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp_instr.status == STARTED and not waitOnFlip:
            theseKeys = key_resp_instr.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_instr_allKeys.extend(theseKeys)
            if len(_key_resp_instr_allKeys):
                key_resp_instr.keys = _key_resp_instr_allKeys[-1].name  # just the last key pressed
                key_resp_instr.rt = _key_resp_instr_allKeys[-1].rt
                key_resp_instr.duration = _key_resp_instr_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=instr_flanker,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            instr_flanker.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if instr_flanker.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in instr_flanker.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "instr_flanker" ---
    for thisComponent in instr_flanker.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for instr_flanker
    instr_flanker.tStop = globalClock.getTime(format='float')
    instr_flanker.tStopRefresh = tThisFlipGlobal
    thisExp.addData('instr_flanker.stopped', instr_flanker.tStop)
    # check responses
    if key_resp_instr.keys in ['', [], None]:  # No response was made
        key_resp_instr.keys = None
    thisExp.addData('key_resp_instr.keys',key_resp_instr.keys)
    if key_resp_instr.keys != None:  # we had a response
        thisExp.addData('key_resp_instr.rt', key_resp_instr.rt)
        thisExp.addData('key_resp_instr.duration', key_resp_instr.duration)
    thisExp.nextEntry()
    # the Routine "instr_flanker" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials = data.TrialHandler2(
        name='trials',
        nReps=2, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('flanker.csv'), 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(trials)  # add the loop to the experiment
    thisTrial = trials.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
    if thisTrial != None:
        for paramName in thisTrial:
            globals()[paramName] = thisTrial[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrial in trials:
        trials.status = STARTED
        if hasattr(thisTrial, 'status'):
            thisTrial.status = STARTED
        currentLoop = trials
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
        if thisTrial != None:
            for paramName in thisTrial:
                globals()[paramName] = thisTrial[paramName]
        
        # --- Prepare to start Routine "fix" ---
        # create an object to store info about Routine fix
        fix = data.Routine(
            name='fix',
            components=[fixation],
        )
        fix.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # store start times for fix
        fix.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        fix.tStart = globalClock.getTime(format='float')
        fix.status = STARTED
        thisExp.addData('fix.started', fix.tStart)
        fix.maxDuration = None
        # keep track of which components have finished
        fixComponents = fix.components
        for thisComponent in fix.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fix" ---
        thisExp.currentRoutine = fix
        fix.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrial, 'status') and thisTrial.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fixation* updates
            
            # if fixation is starting this frame...
            if fixation.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fixation.frameNStart = frameN  # exact frame index
                fixation.tStart = t  # local t and not account for scr refresh
                fixation.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixation, 'tStartRefresh')  # time at next scr refresh
                # update status
                fixation.status = STARTED
                fixation.setAutoDraw(True)
            
            # if fixation is active this frame...
            if fixation.status == STARTED:
                # update params
                pass
            
            # if fixation is stopping this frame...
            if fixation.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixation.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    fixation.tStop = t  # not accounting for scr refresh
                    fixation.tStopRefresh = tThisFlipGlobal  # on global time
                    fixation.frameNStop = frameN  # exact frame index
                    # update status
                    fixation.status = FINISHED
                    fixation.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=fix,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                fix.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if fix.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in fix.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fix" ---
        for thisComponent in fix.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for fix
        fix.tStop = globalClock.getTime(format='float')
        fix.tStopRefresh = tThisFlipGlobal
        thisExp.addData('fix.stopped', fix.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if fix.maxDurationReached:
            routineTimer.addTime(-fix.maxDuration)
        elif fix.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        
        # --- Prepare to start Routine "train_flanker" ---
        # create an object to store info about Routine train_flanker
        train_flanker = data.Routine(
            name='train_flanker',
            components=[flanker_training, key_resp_training_flanker],
        )
        train_flanker.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        flanker_training.setText(stim_flanker)
        # create starting attributes for key_resp_training_flanker
        key_resp_training_flanker.keys = []
        key_resp_training_flanker.rt = []
        _key_resp_training_flanker_allKeys = []
        # store start times for train_flanker
        train_flanker.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        train_flanker.tStart = globalClock.getTime(format='float')
        train_flanker.status = STARTED
        thisExp.addData('train_flanker.started', train_flanker.tStart)
        train_flanker.maxDuration = None
        # keep track of which components have finished
        train_flankerComponents = train_flanker.components
        for thisComponent in train_flanker.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "train_flanker" ---
        thisExp.currentRoutine = train_flanker
        train_flanker.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 2.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrial, 'status') and thisTrial.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *flanker_training* updates
            
            # if flanker_training is starting this frame...
            if flanker_training.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                flanker_training.frameNStart = frameN  # exact frame index
                flanker_training.tStart = t  # local t and not account for scr refresh
                flanker_training.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(flanker_training, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'flanker_training.started')
                # update status
                flanker_training.status = STARTED
                flanker_training.setAutoDraw(True)
            
            # if flanker_training is active this frame...
            if flanker_training.status == STARTED:
                # update params
                pass
            
            # if flanker_training is stopping this frame...
            if flanker_training.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > flanker_training.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    flanker_training.tStop = t  # not accounting for scr refresh
                    flanker_training.tStopRefresh = tThisFlipGlobal  # on global time
                    flanker_training.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'flanker_training.stopped')
                    # update status
                    flanker_training.status = FINISHED
                    flanker_training.setAutoDraw(False)
            
            # *key_resp_training_flanker* updates
            waitOnFlip = False
            
            # if key_resp_training_flanker is starting this frame...
            if key_resp_training_flanker.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                key_resp_training_flanker.frameNStart = frameN  # exact frame index
                key_resp_training_flanker.tStart = t  # local t and not account for scr refresh
                key_resp_training_flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(key_resp_training_flanker, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'key_resp_training_flanker.started')
                # update status
                key_resp_training_flanker.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(key_resp_training_flanker.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(key_resp_training_flanker.clearEvents, eventType='keyboard')  # clear events on next screen flip
            
            # if key_resp_training_flanker is stopping this frame...
            if key_resp_training_flanker.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > key_resp_training_flanker.tStartRefresh + 2-frameTolerance:
                    # keep track of stop time/frame for later
                    key_resp_training_flanker.tStop = t  # not accounting for scr refresh
                    key_resp_training_flanker.tStopRefresh = tThisFlipGlobal  # on global time
                    key_resp_training_flanker.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'key_resp_training_flanker.stopped')
                    # update status
                    key_resp_training_flanker.status = FINISHED
                    key_resp_training_flanker.status = FINISHED
            if key_resp_training_flanker.status == STARTED and not waitOnFlip:
                theseKeys = key_resp_training_flanker.getKeys(keyList=['left','right'], ignoreKeys=["escape"], waitRelease=False)
                _key_resp_training_flanker_allKeys.extend(theseKeys)
                if len(_key_resp_training_flanker_allKeys):
                    key_resp_training_flanker.keys = _key_resp_training_flanker_allKeys[-1].name  # just the last key pressed
                    key_resp_training_flanker.rt = _key_resp_training_flanker_allKeys[-1].rt
                    key_resp_training_flanker.duration = _key_resp_training_flanker_allKeys[-1].duration
                    # was this correct?
                    if (key_resp_training_flanker.keys == str(corr_flanker)) or (key_resp_training_flanker.keys == corr_flanker):
                        key_resp_training_flanker.corr = 1
                    else:
                        key_resp_training_flanker.corr = 0
                    # a response ends the routine
                    continueRoutine = False
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=train_flanker,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                train_flanker.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if train_flanker.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in train_flanker.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "train_flanker" ---
        for thisComponent in train_flanker.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for train_flanker
        train_flanker.tStop = globalClock.getTime(format='float')
        train_flanker.tStopRefresh = tThisFlipGlobal
        thisExp.addData('train_flanker.stopped', train_flanker.tStop)
        # check responses
        if key_resp_training_flanker.keys in ['', [], None]:  # No response was made
            key_resp_training_flanker.keys = None
            # was no response the correct answer?!
            if str(corr_flanker).lower() == 'none':
               key_resp_training_flanker.corr = 1;  # correct non-response
            else:
               key_resp_training_flanker.corr = 0;  # failed to respond (incorrectly)
        # store data for trials (TrialHandler)
        trials.addData('key_resp_training_flanker.keys',key_resp_training_flanker.keys)
        trials.addData('key_resp_training_flanker.corr', key_resp_training_flanker.corr)
        if key_resp_training_flanker.keys != None:  # we had a response
            trials.addData('key_resp_training_flanker.rt', key_resp_training_flanker.rt)
            trials.addData('key_resp_training_flanker.duration', key_resp_training_flanker.duration)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if train_flanker.maxDurationReached:
            routineTimer.addTime(-train_flanker.maxDuration)
        elif train_flanker.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-2.000000)
        
        # --- Prepare to start Routine "feedback_flanker" ---
        # create an object to store info about Routine feedback_flanker
        feedback_flanker = data.Routine(
            name='feedback_flanker',
            components=[flanker_training_feedback],
        )
        feedback_flanker.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from code_3
        if key_resp_training_flanker.keys:
            if key_resp_training_flanker.corr:
                fb_train_flan = "Верно"
            else:
                fb_train_flan = "Неверно"
        flanker_training_feedback.setText(fb_train_flan)
        # store start times for feedback_flanker
        feedback_flanker.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        feedback_flanker.tStart = globalClock.getTime(format='float')
        feedback_flanker.status = STARTED
        thisExp.addData('feedback_flanker.started', feedback_flanker.tStart)
        feedback_flanker.maxDuration = None
        # keep track of which components have finished
        feedback_flankerComponents = feedback_flanker.components
        for thisComponent in feedback_flanker.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "feedback_flanker" ---
        thisExp.currentRoutine = feedback_flanker
        feedback_flanker.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrial, 'status') and thisTrial.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *flanker_training_feedback* updates
            
            # if flanker_training_feedback is starting this frame...
            if flanker_training_feedback.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                flanker_training_feedback.frameNStart = frameN  # exact frame index
                flanker_training_feedback.tStart = t  # local t and not account for scr refresh
                flanker_training_feedback.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(flanker_training_feedback, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'flanker_training_feedback.started')
                # update status
                flanker_training_feedback.status = STARTED
                flanker_training_feedback.setAutoDraw(True)
            
            # if flanker_training_feedback is active this frame...
            if flanker_training_feedback.status == STARTED:
                # update params
                pass
            
            # if flanker_training_feedback is stopping this frame...
            if flanker_training_feedback.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > flanker_training_feedback.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    flanker_training_feedback.tStop = t  # not accounting for scr refresh
                    flanker_training_feedback.tStopRefresh = tThisFlipGlobal  # on global time
                    flanker_training_feedback.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'flanker_training_feedback.stopped')
                    # update status
                    flanker_training_feedback.status = FINISHED
                    flanker_training_feedback.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=feedback_flanker,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                feedback_flanker.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if feedback_flanker.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in feedback_flanker.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "feedback_flanker" ---
        for thisComponent in feedback_flanker.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for feedback_flanker
        feedback_flanker.tStop = globalClock.getTime(format='float')
        feedback_flanker.tStopRefresh = tThisFlipGlobal
        thisExp.addData('feedback_flanker.stopped', feedback_flanker.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if feedback_flanker.maxDurationReached:
            routineTimer.addTime(-feedback_flanker.maxDuration)
        elif feedback_flanker.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        # mark thisTrial as finished
        if hasattr(thisTrial, 'status'):
            thisTrial.status = FINISHED
        # if awaiting a pause, pause now
        if trials.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            trials.status = STARTED
        thisExp.nextEntry()
        
    # completed 2 repeats of 'trials'
    trials.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "instr_flanker_main" ---
    # create an object to store info about Routine instr_flanker_main
    instr_flanker_main = data.Routine(
        name='instr_flanker_main',
        components=[instr_flankr_main, key_resp_instr_main_flanker],
    )
    instr_flanker_main.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for key_resp_instr_main_flanker
    key_resp_instr_main_flanker.keys = []
    key_resp_instr_main_flanker.rt = []
    _key_resp_instr_main_flanker_allKeys = []
    # store start times for instr_flanker_main
    instr_flanker_main.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    instr_flanker_main.tStart = globalClock.getTime(format='float')
    instr_flanker_main.status = STARTED
    thisExp.addData('instr_flanker_main.started', instr_flanker_main.tStart)
    instr_flanker_main.maxDuration = None
    # keep track of which components have finished
    instr_flanker_mainComponents = instr_flanker_main.components
    for thisComponent in instr_flanker_main.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "instr_flanker_main" ---
    thisExp.currentRoutine = instr_flanker_main
    instr_flanker_main.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *instr_flankr_main* updates
        
        # if instr_flankr_main is starting this frame...
        if instr_flankr_main.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instr_flankr_main.frameNStart = frameN  # exact frame index
            instr_flankr_main.tStart = t  # local t and not account for scr refresh
            instr_flankr_main.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instr_flankr_main, 'tStartRefresh')  # time at next scr refresh
            # update status
            instr_flankr_main.status = STARTED
            instr_flankr_main.setAutoDraw(True)
        
        # if instr_flankr_main is active this frame...
        if instr_flankr_main.status == STARTED:
            # update params
            pass
        
        # *key_resp_instr_main_flanker* updates
        waitOnFlip = False
        
        # if key_resp_instr_main_flanker is starting this frame...
        if key_resp_instr_main_flanker.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp_instr_main_flanker.frameNStart = frameN  # exact frame index
            key_resp_instr_main_flanker.tStart = t  # local t and not account for scr refresh
            key_resp_instr_main_flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp_instr_main_flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            key_resp_instr_main_flanker.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp_instr_main_flanker.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp_instr_main_flanker.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp_instr_main_flanker.status == STARTED and not waitOnFlip:
            theseKeys = key_resp_instr_main_flanker.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_instr_main_flanker_allKeys.extend(theseKeys)
            if len(_key_resp_instr_main_flanker_allKeys):
                key_resp_instr_main_flanker.keys = _key_resp_instr_main_flanker_allKeys[-1].name  # just the last key pressed
                key_resp_instr_main_flanker.rt = _key_resp_instr_main_flanker_allKeys[-1].rt
                key_resp_instr_main_flanker.duration = _key_resp_instr_main_flanker_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=instr_flanker_main,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            instr_flanker_main.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if instr_flanker_main.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in instr_flanker_main.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "instr_flanker_main" ---
    for thisComponent in instr_flanker_main.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for instr_flanker_main
    instr_flanker_main.tStop = globalClock.getTime(format='float')
    instr_flanker_main.tStopRefresh = tThisFlipGlobal
    thisExp.addData('instr_flanker_main.stopped', instr_flanker_main.tStop)
    # check responses
    if key_resp_instr_main_flanker.keys in ['', [], None]:  # No response was made
        key_resp_instr_main_flanker.keys = None
    thisExp.addData('key_resp_instr_main_flanker.keys',key_resp_instr_main_flanker.keys)
    if key_resp_instr_main_flanker.keys != None:  # we had a response
        thisExp.addData('key_resp_instr_main_flanker.rt', key_resp_instr_main_flanker.rt)
        thisExp.addData('key_resp_instr_main_flanker.duration', key_resp_instr_main_flanker.duration)
    thisExp.nextEntry()
    # the Routine "instr_flanker_main" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials_2 = data.TrialHandler2(
        name='trials_2',
        nReps=48, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('flanker.csv'), 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(trials_2)  # add the loop to the experiment
    thisTrial_2 = trials_2.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial_2.rgb)
    if thisTrial_2 != None:
        for paramName in thisTrial_2:
            globals()[paramName] = thisTrial_2[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrial_2 in trials_2:
        trials_2.status = STARTED
        if hasattr(thisTrial_2, 'status'):
            thisTrial_2.status = STARTED
        currentLoop = trials_2
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrial_2.rgb)
        if thisTrial_2 != None:
            for paramName in thisTrial_2:
                globals()[paramName] = thisTrial_2[paramName]
        
        # --- Prepare to start Routine "fix" ---
        # create an object to store info about Routine fix
        fix = data.Routine(
            name='fix',
            components=[fixation],
        )
        fix.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # store start times for fix
        fix.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        fix.tStart = globalClock.getTime(format='float')
        fix.status = STARTED
        thisExp.addData('fix.started', fix.tStart)
        fix.maxDuration = None
        # keep track of which components have finished
        fixComponents = fix.components
        for thisComponent in fix.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fix" ---
        thisExp.currentRoutine = fix
        fix.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrial_2, 'status') and thisTrial_2.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fixation* updates
            
            # if fixation is starting this frame...
            if fixation.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fixation.frameNStart = frameN  # exact frame index
                fixation.tStart = t  # local t and not account for scr refresh
                fixation.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixation, 'tStartRefresh')  # time at next scr refresh
                # update status
                fixation.status = STARTED
                fixation.setAutoDraw(True)
            
            # if fixation is active this frame...
            if fixation.status == STARTED:
                # update params
                pass
            
            # if fixation is stopping this frame...
            if fixation.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixation.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    fixation.tStop = t  # not accounting for scr refresh
                    fixation.tStopRefresh = tThisFlipGlobal  # on global time
                    fixation.frameNStop = frameN  # exact frame index
                    # update status
                    fixation.status = FINISHED
                    fixation.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=fix,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                fix.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if fix.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in fix.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fix" ---
        for thisComponent in fix.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for fix
        fix.tStop = globalClock.getTime(format='float')
        fix.tStopRefresh = tThisFlipGlobal
        thisExp.addData('fix.stopped', fix.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if fix.maxDurationReached:
            routineTimer.addTime(-fix.maxDuration)
        elif fix.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        
        # --- Prepare to start Routine "train_flanker" ---
        # create an object to store info about Routine train_flanker
        train_flanker = data.Routine(
            name='train_flanker',
            components=[flanker_training, key_resp_training_flanker],
        )
        train_flanker.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        flanker_training.setText(stim_flanker)
        # create starting attributes for key_resp_training_flanker
        key_resp_training_flanker.keys = []
        key_resp_training_flanker.rt = []
        _key_resp_training_flanker_allKeys = []
        # store start times for train_flanker
        train_flanker.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        train_flanker.tStart = globalClock.getTime(format='float')
        train_flanker.status = STARTED
        thisExp.addData('train_flanker.started', train_flanker.tStart)
        train_flanker.maxDuration = None
        # keep track of which components have finished
        train_flankerComponents = train_flanker.components
        for thisComponent in train_flanker.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "train_flanker" ---
        thisExp.currentRoutine = train_flanker
        train_flanker.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 2.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrial_2, 'status') and thisTrial_2.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *flanker_training* updates
            
            # if flanker_training is starting this frame...
            if flanker_training.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                flanker_training.frameNStart = frameN  # exact frame index
                flanker_training.tStart = t  # local t and not account for scr refresh
                flanker_training.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(flanker_training, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'flanker_training.started')
                # update status
                flanker_training.status = STARTED
                flanker_training.setAutoDraw(True)
            
            # if flanker_training is active this frame...
            if flanker_training.status == STARTED:
                # update params
                pass
            
            # if flanker_training is stopping this frame...
            if flanker_training.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > flanker_training.tStartRefresh + 2.0-frameTolerance:
                    # keep track of stop time/frame for later
                    flanker_training.tStop = t  # not accounting for scr refresh
                    flanker_training.tStopRefresh = tThisFlipGlobal  # on global time
                    flanker_training.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'flanker_training.stopped')
                    # update status
                    flanker_training.status = FINISHED
                    flanker_training.setAutoDraw(False)
            
            # *key_resp_training_flanker* updates
            waitOnFlip = False
            
            # if key_resp_training_flanker is starting this frame...
            if key_resp_training_flanker.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                key_resp_training_flanker.frameNStart = frameN  # exact frame index
                key_resp_training_flanker.tStart = t  # local t and not account for scr refresh
                key_resp_training_flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(key_resp_training_flanker, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'key_resp_training_flanker.started')
                # update status
                key_resp_training_flanker.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(key_resp_training_flanker.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(key_resp_training_flanker.clearEvents, eventType='keyboard')  # clear events on next screen flip
            
            # if key_resp_training_flanker is stopping this frame...
            if key_resp_training_flanker.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > key_resp_training_flanker.tStartRefresh + 2-frameTolerance:
                    # keep track of stop time/frame for later
                    key_resp_training_flanker.tStop = t  # not accounting for scr refresh
                    key_resp_training_flanker.tStopRefresh = tThisFlipGlobal  # on global time
                    key_resp_training_flanker.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'key_resp_training_flanker.stopped')
                    # update status
                    key_resp_training_flanker.status = FINISHED
                    key_resp_training_flanker.status = FINISHED
            if key_resp_training_flanker.status == STARTED and not waitOnFlip:
                theseKeys = key_resp_training_flanker.getKeys(keyList=['left','right'], ignoreKeys=["escape"], waitRelease=False)
                _key_resp_training_flanker_allKeys.extend(theseKeys)
                if len(_key_resp_training_flanker_allKeys):
                    key_resp_training_flanker.keys = _key_resp_training_flanker_allKeys[-1].name  # just the last key pressed
                    key_resp_training_flanker.rt = _key_resp_training_flanker_allKeys[-1].rt
                    key_resp_training_flanker.duration = _key_resp_training_flanker_allKeys[-1].duration
                    # was this correct?
                    if (key_resp_training_flanker.keys == str(corr_flanker)) or (key_resp_training_flanker.keys == corr_flanker):
                        key_resp_training_flanker.corr = 1
                    else:
                        key_resp_training_flanker.corr = 0
                    # a response ends the routine
                    continueRoutine = False
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=train_flanker,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                train_flanker.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if train_flanker.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in train_flanker.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "train_flanker" ---
        for thisComponent in train_flanker.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for train_flanker
        train_flanker.tStop = globalClock.getTime(format='float')
        train_flanker.tStopRefresh = tThisFlipGlobal
        thisExp.addData('train_flanker.stopped', train_flanker.tStop)
        # check responses
        if key_resp_training_flanker.keys in ['', [], None]:  # No response was made
            key_resp_training_flanker.keys = None
            # was no response the correct answer?!
            if str(corr_flanker).lower() == 'none':
               key_resp_training_flanker.corr = 1;  # correct non-response
            else:
               key_resp_training_flanker.corr = 0;  # failed to respond (incorrectly)
        # store data for trials_2 (TrialHandler)
        trials_2.addData('key_resp_training_flanker.keys',key_resp_training_flanker.keys)
        trials_2.addData('key_resp_training_flanker.corr', key_resp_training_flanker.corr)
        if key_resp_training_flanker.keys != None:  # we had a response
            trials_2.addData('key_resp_training_flanker.rt', key_resp_training_flanker.rt)
            trials_2.addData('key_resp_training_flanker.duration', key_resp_training_flanker.duration)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if train_flanker.maxDurationReached:
            routineTimer.addTime(-train_flanker.maxDuration)
        elif train_flanker.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-2.000000)
        # mark thisTrial_2 as finished
        if hasattr(thisTrial_2, 'status'):
            thisTrial_2.status = FINISHED
        # if awaiting a pause, pause now
        if trials_2.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            trials_2.status = STARTED
        thisExp.nextEntry()
        
    # completed 48 repeats of 'trials_2'
    trials_2.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "save" ---
    # create an object to store info about Routine save
    save = data.Routine(
        name='save',
        components=[text],
    )
    save.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for save
    save.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    save.tStart = globalClock.getTime(format='float')
    save.status = STARTED
    thisExp.addData('save.started', save.tStart)
    save.maxDuration = None
    # keep track of which components have finished
    saveComponents = save.components
    for thisComponent in save.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "save" ---
    thisExp.currentRoutine = save
    save.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text* updates
        
        # if text is starting this frame...
        if text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text.frameNStart = frameN  # exact frame index
            text.tStart = t  # local t and not account for scr refresh
            text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text, 'tStartRefresh')  # time at next scr refresh
            # update status
            text.status = STARTED
            text.setAutoDraw(True)
        
        # if text is active this frame...
        if text.status == STARTED:
            # update params
            pass
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=save,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            save.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if save.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in save.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "save" ---
    for thisComponent in save.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for save
    save.tStop = globalClock.getTime(format='float')
    save.tStopRefresh = tThisFlipGlobal
    thisExp.addData('save.stopped', save.tStop)
    thisExp.nextEntry()
    # the Routine "save" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # mark experiment as finished
    endExperiment(thisExp, win=win)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    # stop any playback components
    if thisExp.currentRoutine is not None:
        for comp in thisExp.currentRoutine.getPlaybackComponents():
            comp.stop()
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # return console logger level to WARNING
    logging.console.setLevel(logging.WARNING)
    # mark experiment handler as finished
    thisExp.status = FINISHED
    # run any 'at exit' functions
    for fcn in runAtExit:
        fcn()
    logging.flush()


def quit(thisExp, win=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    logging.flush()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    expInfo = showExpInfoDlg(expInfo=expInfo)
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    setupDevices(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win,
        globalClock='float'
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win)
