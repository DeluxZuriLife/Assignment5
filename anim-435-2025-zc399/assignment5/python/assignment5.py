import os
import argparse

import logging

    FORMAT = '[%(asctime)s] [%(filename)s] [%(levelname)s]  [%(message)s]'
    logging.basicConfig(level=logging.INFO, format=FORMAT)
    logger = logging.getLogger(__name__)

import sys
import maya.cmds as cmds
import maya.mel as mel

WIN = "MakeaUIShapeCalledAWindow"
#if window exists, delete it first to avoid duplicates
def build_ui():
  if cmds.window(WIN, exists=True):
    cmds.deleteUI(WIN)

cmds.window(WIN, title="Make A Shape", widthHeight=(220, 200))
cmds.columnLayout(adjustableColumn=True, rowSpacing=10)
cmds.button(label="Create My Ball", height=28, command=create_sphere)
cmds.separator(h=6, style="in")
cmds.button(label="Create My Box", height=28, command=create_cube)
cmds.separator(h=6, style="in")     
cmds.button(label="Create My Cone", height=28, command=create_cone)
cmds.separator(h=6, style="in")
cmds.button(label="Create My Torus", height=28, command=lambda *_: logger.warning("Sorry, fresh out of Torus."))
cmds.separator(h=6, style="in")
cmds.button(label="Create My Cylinder", height=28, command=lambda *_: logger.warning("Sorry, fresh out of Cylinder."))
cmds.button(label="Close", height=28, command=lambda *_: cmds.deleteUI(WIN))
    cmds.showWindow(WIN)

build_ui()

mylist = ['sphere', 'cube', 'cone']

for shape in mylist:
    logger.info(f'Creating shape: {shape}')
    if shape == 'sphere':
        cmds.polySphere(name='mySphere')
    elif shape == 'cube':
        cmds.polyCube(name='myCube')
    elif shape == 'cone':
        cmds.polyCone(name='myCone')
    else:
        logger.warning(f'Unknown shape: {shape}')

STATE = {}  
def create_sphere(*_):
    xform, _ = cmds.polySphere(name="mySphere", radius=1.0)
    STATE["sphere"] = xform
    cmds.select(xform)
    print("Here ya go:", xform)
logger.info('Here is your Sphere!')
def create_cube(*_):
    xform, _ = cmds.polyCube(name="myCube", width=1.0, height=1.0, depth=1.0)
    STATE["cube"] = xform
    cmds.select(xform)
    print("Here ya go:", xform)
logger.info('You got your Cube!')
def create_cone(*_):
    xform, _ = cmds.polyCone(name="myCone", radius=1.0, height=2.0)
    STATE["cone"] = xform
    cmds.select(xform)
    print("Here ya go:", xform)
logger.info('Here is your Cone!')



