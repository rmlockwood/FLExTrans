#
#   TestbedLogViewer
#
#   Ron Lockwood
#   SIL International
#   6/22/18
#
#   Version 3.17.8 - 12/4/26 - Ron Lockwood
#    Added an Open in Live Rule Tester button that starts the Live Rule Tester on the selected test.
#
#   Version 3.17.7 - 12/4/26 - Ron Lockwood
#    Fixes #1665. The Edit Testbed button opens the Testbed Editor at the test selected in the log.
#
#   Version 3.17.6 - 10/6/26 - Ron Lockwood
#    Added an Edit Transfer Rules button that opens the transfer rules file in XMLmind, the same as the Live Rule Tester's button.
#
#   Version 3.17.5 - 10/6/26 - Ron Lockwood
#    Use the shared Utils.reportTestbedFileMissing message when the testbed file does not exist.
#
#   Version 3.17.4 - 10/5/26 - Ron Lockwood
#    Made the selected-row highlight light gray, the same as in the Testbed Editor, instead of dark blue.
#
#   Version 3.17.3 - 9/28/26 - Ron Lockwood
#    The Edit Testbed button now opens the Testbed Editor instead of XMLmind, and the log viewer comes back up once the editor closes.
#
#   Version 3.17.2 - 9/1/26 - Ron Lockwood
#    Added a code description block at the top with an overview, key features and code structure.
#
#   Version 3.17.1 - 8/31/26 - Ron Lockwood
#    Show under each test a "Rules applied:" node listing the transfer rules that fired for it - each rule's number in the rules file and its comment, plus the lexical units the rule matched.
#    The font size now reaches rows built after it was set, so a node opened later comes up at the size the user chose rather than the default.
#
#   Version 3.17 - 8/26/26 - Ron Lockwood
#    Bumped version.
#
#   Version 3.16.5 - 8/21/26 - Ron Lockwood
#    Fixes #1501. Adjust comment font sizes by the spin control's change.
#
#   Version 3.16.4 - 7/10/26 - Ron Lockwood
#    Type fix: assert logTreeView.header() is not None before using it (the Qt stubs type header() as Optional), clearing the reportOptionalMemberAccess warnings.
#
#   Version 3.16.3 - 6/30/26 - Ron Lockwood
#    Fixes #1397. Shortened file paths shown in user messages with Utils.shortenPathForDisplay().
#
#   Version 3.16.2 - 6/24/26 - Ron Lockwood
#    Made the "Source text:" tooltip translatable.
#
#   Version 3.16.1 - 6/9/26 - Laerke
#    Testbed improvements phase 1. Comment can now be added for a test.
#
#   Version 3.16 - 4/30/26 - Ron Lockwood
#    Bump to version 3.16.
#
#   Version 3.15.1 - 3/6/26 - Ron Lockwood
#    Upgraded to PyQt6 and Python 3.13.
#
#   Version 3.15 - 2/6/26 - Ron Lockwood
#    Bumped to 3.15.
#
#   Version 3.14.1 - 8/13/25 - Ron Lockwood
#    Translate module name.
#
#   Version 3.14 - 7/23/25 - Ron Lockwood
#    Fixes #1016. Repeat the expected result in the actual result column.
#
#   Version 3.13 - 3/10/25 - Ron Lockwood
#    Bumped to 3.13.
#
#   Version 3.12 - 11/2/24 - Ron Lockwood
#    Bumped to 3.12.
#
#   Version 3.11.1 - 9/13/24 - Ron Lockwood
#    Added mixpanel logging.
#
#   Version 3.11 - 8/15/24 - Ron Lockwood
#    Fixes #200. Don't cache the result object. For some reason it causes gaps in the tree view for duplicate results.
#
#   Version 3.10.1 - 2/15/24 - Ron Lockwood
#    Fixes #563. Give a path to the check mark and other icons so they can be found in the Tools folder.
#
#   Version 3.10 - 1/18/24 - Ron Lockwood
#    Bumped to 3.10.
#
#   Version 3.9 - 7/19/23 - Ron Lockwood
#    Bumped version to 3.9
#
#   Version 3.8 - 4/20/23 - Ron Lockwood
#    Reworked import statements
#
#   Version 3.7.3 - 1/10/23 - Ron Lockwood
#    Renamed some functions to be camel case.
#
#   earlier version history removed on 3/10/25
#
#   OVERVIEW (AI generated, then edited)
#
#   This module shows the results of testbed runs. Each run is one line of a tree - when it started and how it came out - and opening it up shows the individual tests, each with the source lexical
#   units that went in, the target text that was expected and the target text that actually came out. Opening a test up further shows the comment the user wrote for it and the transfer rules that
#   fired while it was being translated. Nothing here is edited: the module only reads the testbed results file (Testbed Results File setting) that Start Testbed and End Testbed write between them.
#   The Edit Testbed button is for editing: it closes the viewer, runs the Testbed Editor module on the testbed file, and brings the viewer back up once the editor is closed. If a test (or a row
#   under one) is selected, the editor opens with that test selected; it finds it by the test's id, which a run's copy of the testbed shares with the testbed file. The Open in Live Rule Tester
#   button, enabled once a test (or a row under one) is selected, closes the viewer and starts the Live Rule Tester on that test - its lexical units as they are in the log, i.e. as the test was
#   when it ran, and the text it came from, which the tester looks for the test's words in. The Edit Transfer Rules button opens the transfer rules file in XMLmind XML Editor, the same as the Live Rule Tester's button does. See the design doc at: https://app.moqups.com/pNl8pLlTB6/edit/page/a8dd9b3cb
#
#   Only the most recent MAX_RESULTS_TO_DISPLAY runs are shown - results are kept newest first in the file, so that is simply the top of the list - and a run with no end date-time is skipped
#   altogether, since that is an unfinished run whose tests have no actual results yet.
#
#   WHAT THE TREE LOOKS LIKE
#
#   There are four kinds of row, each a class deriving from BaseTreeItem:
#    - TestStatsItem (top-level)- one testbed run. Column 0 is the start date and time, formatted for the user's locale, and column 1 is the summary "N Tests, N Failed, N Invalid", colored green when 
#      everything passed, orange when something was invalid and red when something failed. Hovering gives how long the run took, worked out from the start and end date-times.
#    - TestResultItem - one test. Column 0 is the source lexical units, color coded the way they are everywhere else in FLExTrans (see processLexicalUnit() in Lib/Testbed.py) and preceded by an icon:
#      a green check when the test passed, a red X when it failed, a yellow triangle when it is invalid. Column 1 is the expected result and column 2 the actual one - in red when it differs from the
#      expected, as the expected repeated in green when it matches, and as n/a for an invalid test, which was never really run. An invalid test's lexical units are all recolored orange and its tooltip
#      carries the reason it is invalid; every test's tooltip names the source text the test came from.
#    - CommentTreeItem - the comment the user wrote for that test, in gray italics. Only there if the test has one.
#    - RulesAppliedTreeItem and AppliedRuleTreeItem - a "Rules applied:" heading with one row under it for each transfer rule that fired for this test, column 0 names the rule by its number in the rules file
#      together with the comment it carried there, and showing in column 1 the lexical units that rule matched. Keeping them under a heading of their own is what lets a test stay a single line until
#      the user opens it up to look at the rules. End Testbed is what works this information out and stores it, so a run made before it started doing that simply has no such rows.
#
#   HOW THE ROWS ARE DRAWN
#
#   The model's data() always returns None - none of this is drawn by the view itself. Every cell is instead a widget handed to the view through setIndexWidget, because the cell contents are html:
#   the lexical unit coloring is spans of html, which a plain view item can't render but a QLabel can. Each item class says what widget it wants through createTheWidget(), which is a QLabel for most
#   cells and, for a test's first column, the ITWidget that puts the pass/fail icon beside the label.
#
#   Those widgets are built lazily, in __createIndex(), the first time the view asks for the row - so a node the user never opens costs nothing to have in the tree. That lazy building is why the font
#   size the spin control sets has to be remembered on the model as well as applied right away: a row built later has to come up at the size the user chose rather than at the default. Applying it
#   means handing the size down the whole tree, and each widget has to be given it outright, since an index widget doesn't reliably inherit the view's font.
#
#   The __cache member and the hashing around it were an attempt to reuse TestResultItem objects for a test that appears in more than one run. It is currently disabled - the hash is hard coded to 1
#   and the line that would store an item is commented out - so every run builds its own items.
#
#   OTHER KEY FEATURES
#
#   The three columns are given 50, 30 and 20 percent of the width on every resize, with a few pixels held back so no horizontal scroll bar appears. The window opens with the most recent run already
#   expanded, and the column headers are bold. When the testbed language is right to left the whole tree is laid out right to left and the labels are aligned to match.
#
#   CODE STRUCTURE
#
#   Top to bottom the file goes: the docs dictionary FlexTools displays, the icon file names and MAX_RESULTS_TO_DISPLAY, the Stats class (a run's start and end times and its test counts, plus the
#   elapsed time and the colored summary string built from them), the four tree item classes and their BaseTreeItem base, ITWidget, TestbedLogModel, the LogViewerMain window, and then
#   RunTestbedLogViewer(), MainFunction() and the FlexToolsModule declaration at the very bottom that FlexTools looks for.
#
#   SetupModelData() is where the tree gets built, walking the results, the testbeds inside each result and the tests inside each testbed. RunTestbedLogViewer() is the entry point, and the Live Rule
#   Tester calls it directly as well - its View Testbed Log button closes the tester, runs this, and then reopens the tester.
#
#   RunTestbedLogViewer() loops for the sake of the Edit Testbed button. The Testbed Editor has a window of its own and can't be opened on top of this one, so the button just sets
#   startTestbedEditor (and testIDToEdit, from getSelectedTestID()) and closes the viewer. When app.exec() returns, the loop sees the flag, runs the editor's MainFunction() with that test id, and
#   then goes round to build the viewer again. That is also why
#   RunTestbedLogViewer() takes DB and modify even though the viewer itself never touches the project - they are handed on to the editor.
#
#   The Open in Live Rule Tester button works the other way round: the button sets testForTester (a TestForTester, from Testbed.py, holding the test's lexical units and origin) and closes the
#   viewer, and RunTestbedLogViewer() stops looping and returns it (the Testbed Editor's own Open in Live Rule Tester button ends up here too, since RunTestbedEditor() returns one). It returns
#   None when the viewer was closed any other way. The Live Rule Tester's View Testbed Log loop restarts the tester on the test; run from FlexTools, MainFunction() starts the tester itself and brings the viewer back up once it closes. Either way the
#   tester is run by the outermost tool, so the tools never nest more than one deep.
#

import os
import re
import xml.etree.ElementTree as ET
from subprocess import call

from PyQt6 import QtGui, QtCore
from PyQt6 import QtWidgets
from PyQt6.QtWidgets import QMainWindow, QDialogButtonBox, QApplication, QMessageBox
from PyQt6.QtCore import QCoreApplication, QDateTime

from SIL.LCModel import *   # type: ignore
from flextoolslib import * # type: ignore

import Mixpanel
import FTPaths
import Utils
import ReadConfig
from Testbed import *
from TestbedLog import Ui_TestbedLogWindow

# Define _translate for convenience
_translate = QCoreApplication.translate
TRANSL_TS_NAME = 'TestbedLogViewer'

translators = []
app = QApplication.instance()

if app is None:
    app = QApplication(['FLExTrans'])

# This is just for translating the docs dictionary below
Utils.loadTranslations([TRANSL_TS_NAME], translators)

# libraries that we will load down in the main function
librariesToTranslate = ['ReadConfig', 'Utils', 'Mixpanel', 'TestbedLog', 'Testbed', 'TestbedValidator'] 

#----------------------------------------------------------------
# Documentation that the user sees:
docs = {FTM_Name       : _translate("TestbedLogViewer", "Testbed Log Viewer"),
        FTM_Version    : "3.17.8",
        FTM_ModifiesDB : False,
        FTM_Synopsis   : _translate("TestbedLogViewer", "View testbed run results."),
        FTM_Help       : "", 
        FTM_Description: _translate("TestbedLogViewer", 
"""View testbed run results. The maximum number of results to display is set by default to 50.""")}
                 
GREEN_CHECK =     'Light_green_check.png'        
RED_X =           'Red_x.png'
YELLOW_TRIANGLE = 'Yellow_triangle.png'
MAX_RESULTS_TO_DISPLAY = 50

# The selected-row highlight. Matches TEST_HIGHLIGHT_COLOR in TestBedEditor.py so both windows look alike; the default dark blue makes the colored html in the cells hard to read.
TEST_HIGHLIGHT_COLOR = QtGui.QColor('#D3D3D3')

color_re = re.compile('color:#......')
colorNumPunc = 'color:#'+PUNC_COLOR

class Stats():
    def __init__(self, dateTimeStart, dateTimeEnd, totalTests, numFailed, numInvalid):
        self.dateTimeStart = dateTimeStart
        self.dateTimeEnd = dateTimeEnd
        self.totalTests = totalTests
        self.numFailed = numFailed
        self.numInvalid = numInvalid
    
    def getTestElapsedSeconds(self):
        try:
            # Turn the strings into datetime objects
            startDT = QDateTime.fromString(self.dateTimeStart, XML_DATETIME_FORMAT_QT)
            endDT = QDateTime.fromString(self.dateTimeEnd, XML_DATETIME_FORMAT_QT)
        except:
            return 0
        
        return startDT.secsTo(endDT)
        
    def getTestResultSummary(self):
        if self.numFailed > 0:
            myColor = NOT_FOUND_COLOR
        elif self.numInvalid > 0:
            myColor = PUNC_COLOR
        else:
            myColor = SUCCESS_COLOR

        myStr = _translate("TestbedLogViewer", '{total} Tests, {failed} Failed, {invalid} Invalid').format(total=self.totalTests, failed=self.numFailed, invalid=self.numInvalid)

        p = ET.Element('p')
        outputLUSpan(p, myColor, myStr, False) #rtl
        return ET.tostring(p, encoding='unicode')

    
# An item that can be used to populate a tree view, knowing it's place in the model
class BaseTreeItem(object):
    
    def __init__(self, inParentItem, rtl):
        self.parent = inParentItem
        self.rtl = rtl
        self.children = []
        self.index = None
        self.widget = [None, None, None, None]
    
    def isRTL(self):
        return self.rtl
    
    def AddChild(self, inChild):
        self.children.append(inChild)
    
    def GetChildCount(self):
        return len(self.children)
        
    def GetChild(self, row):
        return self.children[row]
    
    def GetParent(self):
        return self.parent
    
    def ColumnCount(self):
        raise Exception(_translate("TestbedLogViewer", "Column Count Not Specified!!"))
    
    def Data(self, inColumn):
        raise Exception(_translate("TestbedLogViewer", "Data gather method not implemented!"))
    
    def Parent(self):
        return self.parent
    
    def Row(self):
        if self.parent:
            return self.parent.children.index(self)
        return 0

    # Set the size of the fonts of this item's widgets. The tree view's own font doesn't reliably reach them: they are index widgets rather than rows the view draws itself, and any of them carrying
    # a style sheet that mentions a font property stops inheriting the view's font altogether. So each one is given the size outright.
    def setFontPointSize(self, pointSize):

        for widget in self.widget:

            if widget is not None:

                font = widget.font()
                font.setPointSize(pointSize)
                widget.setFont(font)

    def createTheWidget(self, col):
        return QtWidgets.QLabel()
    
# Represents the root of the tree    
class RootTreeItem(BaseTreeItem):
    def __init__(self):
        super(RootTreeItem, self).__init__(None, False)
        
    def ColumnCount(self):
        return 3
    
    def Data(self, inColumn):
        # These become the column headers
        if inColumn == 0:
            return _translate("TestbedLogViewer", "Source Lexical Unit(s)")
        if inColumn == 1:
            return _translate("TestbedLogViewer", "Expected Result")
        if inColumn == 2:
            return _translate("TestbedLogViewer", "Actual Result")
        return ""
    
class TestStatsItem(BaseTreeItem):
    def __init__(self, inParent, rtl, statsObj):
        
        super(TestStatsItem, self).__init__(inParent, rtl)
        self.statsObj = statsObj
        self.localizedDTformatter = Utils.LocalizedDateTimeFormatter()
        
    def ColumnCount(self):
        return 3
    
    def Data(self, inColumn):
        # Date and time of the test
        if inColumn == 0:
            try:
                # Reformat the time string according the locale
                startDT = QDateTime.fromString(self.statsObj.dateTimeStart, XML_DATETIME_FORMAT_QT)
                retStr = self.localizedDTformatter.formatDateTime(startDT)
            except:
                retStr = _translate("TestbedLogViewer", "Date format error.")
            return retStr
        # Results summary
        elif inColumn == 1:
            return self.statsObj.getTestResultSummary()
        return ''

    def createTheWidget(self, col):
        myLabel = QtWidgets.QLabel()
        myLabel.setText(self.Data(col))
        if self.isRTL():
            myLabel.setAlignment(QtCore.Qt.AlignmentFlag.AlignRight)
        
        # Create the elapsed time tooltip
        total_secs = self.statsObj.getTestElapsedSeconds()
        minutes = total_secs // 60
        sec = total_secs % 60
        
        if minutes == 1:
            tipStr = _translate("TestbedLogViewer", 'Test completed in 1 minute and {seconds} seconds').format(seconds=sec)
        else:
            tipStr = _translate("TestbedLogViewer", 'Test completed in {minutes} minute and {seconds} seconds').format(seconds=sec, minutes=minutes)
        
        myLabel.setToolTip(tipStr)
        return myLabel

class TestResultItem(BaseTreeItem):
    
    def __init__(self, inParent, rtl, testID, testerLexicalUnits, LUString, formattedLexicalUnitsString, expectedStr, actualStr, valid, origin, invalidReason, greenCheck, redX, yellowTriangle):
        super(TestResultItem, self).__init__(inParent, rtl)

        # The test's uuid, the same as the test's in the testbed file, so the Edit Testbed button can have the Testbed Editor open at this test.
        self.testID = testID

        # The test's lexical units as an unescaped data stream, which the Open in Live Rule Tester button hands to the tester.
        self.testerLexicalUnits = testerLexicalUnits
        self.unformattedLexicalUnitsString = LUString
        self.formattedLexicalUnitsString = formattedLexicalUnitsString
        self.expectedStr = expectedStr
        self.actualStr = actualStr
        self.invalid = not valid
        self.origin = origin
        self.invalidReason = invalidReason
        self.greenCheck = greenCheck
        self.redX = redX
        self.yellowTriangle = yellowTriangle
        
    def testFailed(self):
        if self.expectedStr != self.actualStr:
            return True

        return False
        
    def isInvalid(self):
        return self.invalid
    
    def getFormattedLUString(self):
        return self.formattedLexicalUnitsString
    
    def getLUString(self):
        return self.unformattedLexicalUnitsString

    def getTestID(self):
        return self.testID

    def getTestForTester(self):

        # What the Open in Live Rule Tester button sends: the lexical units, and the text the test came from, which the tester looks for the test's words in.
        return TestForTester(self.testerLexicalUnits, self.origin)

    def ColumnCount(self):
        return 3
    
    def Data(self, inColumn):
        # Lexical units
        if inColumn == 0:
            if self.isInvalid():
                
                myStr = self.getFormattedLUString()
                
                # Change the colors to orange when it's invalid
                myStr = color_re.sub(colorNumPunc, myStr) 
                
                return myStr
            else:
                return self.getFormattedLUString() 
            
        # Expected results
        elif inColumn == 1:
            return self.expectedStr
        
        # Actual results
        elif inColumn == 2:
            if self.isInvalid():
                return 'n/a'
            elif self.testFailed():
                p = ET.Element('p')
                outputLUSpan(p, NOT_FOUND_COLOR, self.actualStr, False) #rtl
                return ET.tostring(p, encoding='unicode')
            else:
                # Repeate the expected result in the actual result column
                p = ET.Element('p')
                outputLUSpan(p, SUCCESS_COLOR, self.expectedStr, False) #rtl
                return ET.tostring(p, encoding='unicode')
        return ''
    
    def createTheWidget(self, col):
        
        # Lexical units
        if col == 0:
            myWidget = ITWidget(self.isRTL())
            myWidget.setText(self.Data(col))

            # Get the appropriate icon
            if self.isInvalid():
                myIcon = self.yellowTriangle
            elif self.testFailed():
                myIcon = self.redX
            else:
                myIcon = self.greenCheck

            myWidget.setIcon(myIcon)
            
            # Set the tool tip text
            tip = _translate("TestbedLogViewer", 'Source text: {origin}.').format(origin=self.origin)
            
            # if a lexical unit is invalid add the reason it's invalid to the tooltip
            if self.isInvalid():
                tip += ' ' + self.invalidReason
            myWidget.setToolTip(tip)

        # Expected and actual results
        else:
            myWidget = QtWidgets.QLabel(self.Data(col))
            
        return myWidget

# A row under a test result holding the comment the user wrote for that test.
class CommentTreeItem(BaseTreeItem):

    def __init__(self, inParent, rtl, commentText):
        super(CommentTreeItem, self).__init__(inParent, rtl)
        self.commentText = commentText

    def ColumnCount(self):
        return 3

    def Data(self, inColumn):
        if inColumn == 0:
            return _translate("TestbedLogViewer", "Comment: {comment}").format(comment=self.commentText)
        return ""

    def createTheWidget(self, col):
        label = QtWidgets.QLabel(self.Data(col))
        if col == 0:
            label.setStyleSheet("color: gray; font-style: italic;")
        return label

# The row under a test result that gathers up the transfer rules that fired for that test. It holds nothing itself beyond its heading - the rules hang underneath it (see AppliedRuleTreeItem), so
# that a test result stays a single line until the user opens this node up to look at the rules.
class RulesAppliedTreeItem(BaseTreeItem):

    def ColumnCount(self):
        return 3

    def Data(self, inColumn):
        if inColumn == 0:
            return _translate("TestbedLogViewer", "Rules applied:")
        return ""

    def createTheWidget(self, col):
        label = QtWidgets.QLabel(self.Data(col))
        if col == 0:
            label.setStyleSheet("color: gray;")
        return label

# A row under the "Rules applied:" node for one transfer rule that fired while that test was being translated: which rule it was, and the lexical units the rule matched, color-coded the same way
# the test's own lexical units are. The rule is named by its sequential number in the transfer rules file together with the comment it carried there when the test was run - the number on its own
# would go stale as soon as a rule is added to or removed from the file.
class AppliedRuleTreeItem(BaseTreeItem):

    def __init__(self, inParent, rtl, ruleNum, ruleComment, luList):
        super(AppliedRuleTreeItem, self).__init__(inParent, rtl)
        self.ruleNum = ruleNum
        self.ruleComment = ruleComment

        # Leave out the dummy EOL lexical unit that ends every test line. It's there to keep a rule from running on into the next test, not something the user put in the test.
        self.luList = [lu for lu in luList if lu != EOL_LEXICAL_UNIT]

    def ColumnCount(self):
        return 3

    def Data(self, inColumn):

        # Which rule it was
        if inColumn == 0:

            if self.ruleComment:
                return _translate("TestbedLogViewer", "Rule {number}: {comment}").format(number=self.ruleNum, comment=self.ruleComment)

            return _translate("TestbedLogViewer", "Rule {number}").format(number=self.ruleNum)

        # The lexical units the rule matched
        elif inColumn == 1:

            paragraphEl = ET.Element('p')

            for lexUnit in self.luList:

                processLexicalUnit(lexUnit + ' ', paragraphEl, self.isRTL(), True)

            return ET.tostring(paragraphEl, encoding='unicode')

        return ""

    def createTheWidget(self, col):
        label = QtWidgets.QLabel(self.Data(col))
        if col == 0:
            label.setStyleSheet("color: gray; font-weight: bold;")
        return label

# A widget for an icon and text
class ITWidget(QtWidgets.QWidget):

    def __init__(self, rtl):
        super(ITWidget, self).__init__()
        self.rtl = rtl
        self.autoFillBackground()
        self.__create()

    def __create(self):
        layout = QtWidgets.QHBoxLayout()
        self.iconLabel = QtWidgets.QLabel()
        self.textLabel = QtWidgets.QLabel()
        
        if self.rtl:
            layout.addWidget(self.iconLabel)
            layout.addWidget(self.textLabel,1)
        else:
            layout.addWidget(self.iconLabel)
            layout.addWidget(self.textLabel,1)
        layout.setContentsMargins(0,0,0,0)
        self.setLayout(layout)
    
    def setText(self, myText):
        self.textLabel.setText(myText)
        
    def setIcon(self, myIcon):
        self.iconLabel.setPixmap(myIcon)
        
    def setToolTip(self, myTip):
        self.textLabel.setToolTip(myTip)
        
class TestbedLogModel(QtCore.QAbstractItemModel):

    def __init__(self, resultsXMLObj, parent=None):

        self.__view = None
        self.rtl = resultsXMLObj.isRTL()
        self.greenCheck = QtGui.QPixmap(os.path.join(FTPaths.TOOLS_DIR, GREEN_CHECK))
        self.redX = QtGui.QPixmap(os.path.join(FTPaths.TOOLS_DIR, RED_X))
        self.yellowTriangle = QtGui.QPixmap(os.path.join(FTPaths.TOOLS_DIR, YELLOW_TRIANGLE))
        self.__cache = {}

        # The font size the user has dialed in, or None until they have. Kept here because the widgets of a row aren't built until the view first asks for that row - a node the user has never
        # opened has no widgets yet - so a size set now has to be remembered and given to those widgets when they are eventually built.
        self.__fontPointSize = None

        # initialize base class
        super(TestbedLogModel, self).__init__(parent)

        self.resultsXMLObj = resultsXMLObj

        # set the root item to add other items to
        self.rootItem = RootTreeItem()

        # setup the data
        self.SetupModelData()
    
    def getRTL(self):
        return self.rtl
    
    def setView(self, view):
        self.__view = view

    # Set the font size for the whole tree: every widget that has been built so far, and - by way of the remembered size - every one built from here on.
    def setFontPointSize(self, pointSize):

        self.__fontPointSize = pointSize

        self.applyFontPointSize(self.rootItem, pointSize)

    # Hand a size down to an item and everything under it.
    def applyFontPointSize(self, item, pointSize):

        item.setFontPointSize(pointSize)

        for child in item.children:

            self.applyFontPointSize(child, pointSize)

    def getStats(self, resultObj):
        
        dateTimeStart = resultObj.getStartDateTime()
        dateTimeEnd = resultObj.getEndDateTime()
        
        totalTests = resultObj.getNumTests()
        
        (numFailed, numInvalid) = resultObj.getFailedAndInvalid()
        
        # Create a statistics object with the data from this result
        statsObj = Stats(dateTimeStart, dateTimeEnd, totalTests, numFailed, numInvalid)
        
        return statsObj
        
    def SetupModelData(self):
        
        objList = self.resultsXMLObj.getTestbedResultXMLObjectList()
        maxResults = len(objList)
        
        # Set max test results to display
        if maxResults > MAX_RESULTS_TO_DISPLAY:
            maxResults = MAX_RESULTS_TO_DISPLAY

        resultsCount = 1
        
        # Loop through the test results
        for resultObj in objList: # Just show the last X
            
            if resultsCount > maxResults:
                break
            
            # If this is an incomplete test (no end date-time), skip it
            if resultObj.isIncomplete():
                continue
            
            resultsCount += 1
            
            # Set the stats branch of the tree
            statsObj = self.getStats(resultObj)
            statsItem = TestStatsItem(self.rootItem, self.getRTL(), statsObj)
            
            ## Set the leaves on this branch -- each individual test result
            # Loop through the testbeds
            for testbed in resultObj.getFLExTransTestbedXMLObjectList():
                # Loop through the tests
                for i, test in enumerate(testbed.getTestXMLObjectList()):
                    
                    # Use the dump of the test XML node as the hash key
                    testNodeStr = ET.tostring(test.getTestNode(), encoding='unicode')

                    # But remove the unique id in the string
                    myHash = 1 # hash(Utils.removeTestID(testNodeStr))
                    
                    # Check if we have cached this test object and use it if we have
                    if myHash in self.__cache:
                        
                        resultItem = self.__cache[myHash]
                    # Otherwise build the TestResultItem object and then add it to the cache
                    else:
                        # Use get() for the id rather than getID(), so a results file from before tests had ids doesn't crash the viewer.
                        testID = test.getTestNode().attrib.get(ID)

                        resultItem = TestResultItem(statsItem,  self.getRTL(), testID, test.getApertiumString(escape=False), test.getLUString(), test.getFormattedLUString(self.getRTL()), test.getExpectedResult(), \
                                  test.getActualResult(), test.isValid(), test.getOrigin(), test.getInvalidReason(), self.greenCheck, self.redX, self.yellowTriangle)
                        
                        # Add a child row for the comment the user wrote for this test
                        commentText = test.getComment()

                        if commentText:

                            commentItem = CommentTreeItem(resultItem, self.getRTL(), commentText)
                            resultItem.AddChild(commentItem)

                        # Gather the transfer rules that fired for this test under a "Rules applied:" node the user can open up
                        appliedRuleList = test.getAppliedRules()

                        if appliedRuleList:

                            rulesItem = RulesAppliedTreeItem(resultItem, self.getRTL())
                            resultItem.AddChild(rulesItem)

                            for ruleNum, ruleComment, luList in appliedRuleList:

                                rulesItem.AddChild(AppliedRuleTreeItem(rulesItem, self.getRTL(), ruleNum, ruleComment, luList))

                        #self.__cache[myHash] = resultItem
                                     
                    # Add the result item to the current stats item
                    statsItem.AddChild(resultItem)
            
            # Add to the root
            self.rootItem.AddChild(statsItem)

    def index(self, row, column, parentindex): 
        
        if parentindex.isValid():
            nodeS = parentindex.internalPointer()
            nodeX = nodeS.GetChild(row)
            index = self.__createIndex(row, column, nodeX)
        else:
            nodeS = self.rootItem
            nodeX = nodeS.GetChild(row)
            index = self.__createIndex(row, column, nodeX)
        return index


    def __createIndex(self, row, column, node):

        if node.index == None:

            index = self.createIndex(row, column, node)
            node.index = index

        if node.widget[column] is None:
            
            # Create the needed widget depending on item type
            widget = node.createTheWidget(column)

            # Bring it up at the size that is in force, which the user may well have set long before they opened the node this row sits under.
            if self.__fontPointSize is not None:

                widgetFont = widget.font()
                widgetFont.setPointSize(self.__fontPointSize)
                widget.setFont(widgetFont)

            node.widget[column] = widget

            if self.__view:

                self.__view.setIndexWidget(self.createIndex(row, column, node), widget)

        return node.index

    def parent(self, childindex):

        if not childindex.isValid():
            return QtCore.QModelIndex()
        
        child_item = childindex.internalPointer()
        if not child_item:
            return QtCore.QModelIndex()
        
        parent_item = child_item.GetParent()
        
        if parent_item == self.rootItem:
            return QtCore.QModelIndex()
        
        return self.createIndex(parent_item.Row(), 0, parent_item)
                    
    def rowCount(self, parentindex):
        
        if parentindex.column() > 0:
            return 0
        
        item = None
        if not parentindex.isValid():
            item = self.rootItem
        else:
            item = parentindex.internalPointer()
            
        return item.GetChildCount()

    def columnCount(self, parentindex):
        
        if not parentindex.isValid():
            return self.rootItem.ColumnCount()
        
        return parentindex.internalPointer().ColumnCount()
    
    def data(self, index, role):

        # handled in the widgets
        return None
    
    def headerData(self, column, orientation, role):
        if (orientation == QtCore.Qt.Orientation.Horizontal and
        role == QtCore.Qt.ItemDataRole.DisplayRole):
            try:
                return self.rootItem.Data(column)
            except IndexError:
                pass

        if role == QtCore.Qt.ItemDataRole.TextAlignmentRole:
            if self.getRTL():
                return QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignCenter
        
        return QtCore.QVariant()
                
class LogViewerMain(QMainWindow):

    def __init__(self, resultsXMLObj, testbedPath, transferRulesFile):
        QMainWindow.__init__(self)
        self.ui = Ui_TestbedLogWindow()
        self.ui.setupUi(self)

        self.setWindowIcon(QtGui.QIcon(os.path.join(FTPaths.TOOLS_DIR, 'FLExTransWindowIcon.ico')))

        self.testbedPath = testbedPath
        self.transferRulesFile = transferRulesFile

        # Set by the Edit Testbed button. RunTestbedLogViewer() reads it after the window closes to decide whether to run the Testbed Editor.
        self.startTestbedEditor = False

        # Also set by the Edit Testbed button: the id of the test selected in the log, which the Testbed Editor opens at. None when no test is selected.
        self.testIDToEdit = None

        # Set by the Open in Live Rule Tester button to the selected test's lexical units and origin. RunTestbedLogViewer() returns it so the Live Rule Tester starts on that test.
        self.testForTester = None

        self.__model = TestbedLogModel(resultsXMLObj)
        self.ui.logTreeView.setModel(self.__model)
        self.__model.setView(self.ui.logTreeView)

        # Use a light gray selection highlight instead of the default dark blue, the same as the Testbed Editor.
        treePalette = self.ui.logTreeView.palette()
        treePalette.setColor(QtGui.QPalette.ColorRole.Highlight, TEST_HIGHLIGHT_COLOR)
        treePalette.setColor(QtGui.QPalette.ColorRole.HighlightedText, treePalette.color(QtGui.QPalette.ColorRole.Text))
        self.ui.logTreeView.setPalette(treePalette)

        # check the text direction of the test language
        if self.__model.getRTL():
            self.ui.logTreeView.setLayoutDirection(QtCore.Qt.LayoutDirection.RightToLeft)
        
        self.ui.OKButton.clicked.connect(self.okClicked)
        self.ui.editTestbedButton.clicked.connect(self.EditTestbedClicked)
        self.ui.editTransferRulesButton.clicked.connect(self.EditTransferRulesClicked)
        self.ui.openInTesterButton.clicked.connect(self.OpenInTesterClicked)
        self.ui.fontSizeSpinBox.valueChanged.connect(self.FontSizeSpinBoxClicked)

        # The Open in Live Rule Tester button needs a test, so enable it only while one (or a row under one) is selected. selectionModel() is typed as Optional in the Qt stubs, but a view
        # always has one once its model is set (above).
        selectionModel = self.ui.logTreeView.selectionModel()
        assert selectionModel is not None
        selectionModel.currentChanged.connect(self.UpdateOpenInTesterButton)

        # Start the font size at 12. Call the handler outright rather than leaving it to the signal, which doesn't fire if the spin control already stands at 12.
        self.ui.fontSizeSpinBox.setValue(12)
        self.FontSizeSpinBoxClicked()
        
        # Make the header text bold. header() is typed as Optional in the Qt stubs but a QTreeView always has one; assert it so we can use it.
        header = self.ui.logTreeView.header()
        assert header is not None

        headerFont = header.font()
        headerFont.setBold(True)
        header.setFont(headerFont)

    def FontSizeSpinBoxClicked(self):

        currentSize = self.ui.fontSizeSpinBox.value()

        myFont = self.ui.logTreeView.font()
        myFont.setPointSize(currentSize)
        self.ui.logTreeView.setFont(myFont)

        self.__model.setFontPointSize(currentSize)

    def getModel(self):
        return self.__model
    
    def okClicked(self):
        self.retValue = QDialogButtonBox.StandardButton.Ok
        self.close()

    def EditTestbedClicked(self):

        # Remember the selected test so the Testbed Editor opens at it.
        self.testIDToEdit = self.getSelectedTestID()

        # Close the viewer and RunTestbedLogViewer() will run the Testbed Editor and then reopen the viewer.
        self.startTestbedEditor = True
        self.close()

    def OpenInTesterClicked(self):

        item = self.getSelectedTestItem()

        if item is None:

            return

        # Close the viewer and RunTestbedLogViewer() will hand the test to the Live Rule Tester.
        self.testForTester = item.getTestForTester()
        self.close()

    def UpdateOpenInTesterButton(self):

        self.ui.openInTesterButton.setEnabled(self.getSelectedTestItem() is not None)

    def getSelectedTestItem(self):

        currentIndex = self.ui.logTreeView.currentIndex()

        if not currentIndex.isValid():

            return None

        item = currentIndex.internalPointer()

        # A comment, "Rules applied:" or rule row belongs to the test above it, so walk up to that test. A run row (or the root) has no test above it, so there is no test to use.
        while item is not None and not isinstance(item, TestResultItem):

            item = item.GetParent()

        return item

    def getSelectedTestID(self):

        item = self.getSelectedTestItem()

        if item is None:

            return None

        return item.getTestID()

    def EditTransferRulesClicked(self):

        # Warn and bail if the transfer rules file isn't there.
        if not self.transferRulesFile or not os.path.exists(self.transferRulesFile):

            QMessageBox.warning(self, _translate("TestbedLogViewer", 'Not Found Error'), _translate("TestbedLogViewer", 'Transfer rule file: {transferRulesFile} does not exist.').format(transferRulesFile=Utils.shortenPathForDisplay(self.transferRulesFile or '')))
            return

        # Launch the XMLmind XML Editor (xxe) on the file, the same way the Live Rule Tester's Edit Transfer Rules button does.
        xxe = os.path.join(os.environ['ProgramFiles(x86)'], 'XMLmind_XML_Editor', 'bin', 'xxe.exe')
        call([xxe, self.transferRulesFile])

    def resizeEvent(self, event):
        QMainWindow.resizeEvent(self, event)
        self.myResize()
        
    def myResize(self):    
        myWidth = self.ui.logTreeView.width()
        
        colWidthReduction = 7 # so we don't go over total width and get a horizontal scrollbar
        
        # Set the width of the columns
        self.ui.logTreeView.setColumnWidth(0, myWidth*5//10-colWidthReduction) 
        self.ui.logTreeView.setColumnWidth(1, myWidth*3//10-colWidthReduction) 
        self.ui.logTreeView.setColumnWidth(2, myWidth*2//10-colWidthReduction)
    
def RunTestbedLogViewer(DB, report, modify):

    # Show the viewer, and return a TestForTester for a test the user sent to the Live Rule Tester (from here or from the Testbed Editor opened from here), or None.
    translators = []
    app = QApplication.instance()

    if app is None:
        app = QApplication(['FLExTrans'])

    Utils.loadTranslations(librariesToTranslate + [TRANSL_TS_NAME], 
                           translators, loadBase=True)

    # Read the configuration file 
    configMap = ReadConfig.readConfig(report)
    if not configMap:
        return None

    # Log the start of this module on the analytics server if the user allows logging.
    Mixpanel.LogModuleStarted(configMap, report, docs[FTM_Name], docs[FTM_Version])

    testbedPath = ReadConfig.getConfigVal(configMap, ReadConfig.TESTBED_FILE, report)

    if not testbedPath:
        return None
    
    # We can't do anything if there is no testbed
    if os.path.exists(testbedPath) == False:
        Utils.reportTestbedFileMissing(report)
        return None

    # Get the path to the transfer rules file for the Edit Transfer Rules button. Don't give an error here; the button reports a missing file when it's clicked.
    transferRulesFile = ReadConfig.getConfigVal(configMap, ReadConfig.TRANSFER_RULES_FILE, report, giveError=False)

    # Keep showing the viewer until the user closes it some way other than the Edit Testbed button. That button closes the viewer so the Testbed Editor can run, and then we come back round.
    startTestbedEditor = True

    while startTestbedEditor:

        ## Load the testbed results

        # Create an object for the testbed results file
        resultsFileObj = FlexTransTestbedResultsFile(report)

        # Get previous results
        resultsXMLObj = resultsFileObj.getResultsXMLObj()

        window = LogViewerMain(resultsXMLObj, testbedPath, transferRulesFile)

        window.show()
        window.myResize()

        if len(window.getModel().rootItem.children) > 0:

            firstIndex = window.getModel().rootItem.children[0].index
            window.ui.logTreeView.expand(firstIndex)

        app.exec()

        # Save the flags, then explicitly destroy the window before the editor builds its own, the same way the Live Rule Tester does it.
        startTestbedEditor = window.startTestbedEditor
        testIDToEdit = window.testIDToEdit
        testForTester = window.testForTester
        window.deleteLater()
        del window

        # The user sent a test to the Live Rule Tester, so stop here and let the caller start the tester on it.
        if testForTester is not None:

            return testForTester

        if startTestbedEditor:

            # Open the editor at the test that was selected in the log, if any.
            from TestBedEditor import RunTestbedEditor as TE
            testForTester, _ = TE(DB, report, modify, testIDToSelect=testIDToEdit)

            # The user sent a test to the Live Rule Tester from the editor, so stop here as well rather than bringing the viewer back.
            if testForTester is not None:

                return testForTester

    return None

def MainFunction(DB, report, modify):

    # Run from FlexTools. If the user sends a test to the Live Rule Tester, run the tester on it and then bring the viewer back up, the same way the tools the tester launches come back to it.
    while True:

        testForTester = RunTestbedLogViewer(DB, report, modify)

        if testForTester is None:

            break

        from LiveRuleTesterTool import MainFunction as LRT
        LRT(DB, report, modify, testForTester=testForTester)

#----------------------------------------------------------------
# The name 'FlexToolsModule' must be defined like this:
FlexToolsModule = FlexToolsModuleClass(runFunction = MainFunction,
                                       docs = docs)
            
#----------------------------------------------------------------
if __name__ == '__main__':
    FlexToolsModule.Help()
