#
#   Testbed
#
#   Ron Lockwood
#   SIL International
#   12/24/2022
#
#   Version 3.17.14 - 12/4/26 - Ron Lockwood
#    Let toApertiumString() and getApertiumString() leave the headwords unescaped, and add TestForTester, for opening a test in the Live Rule Tester.
#
#   Version 3.17.13 - 12/4/26 - Ron Lockwood
#    Fixes #1665. Keep the old test's id when a test is overwritten so testbed runs still match it.
#
#   Version 3.17.12 - 10/20/26 - Ron Lockwood
#    Added refreshLexicalUnitList so the Testbed Editor can revalidate a test after rewriting its lexical units.
#
#   Version 3.17.11 - 10/13/26 - Ron Lockwood
#    Added loadDatedTestbedResults and removeTestbedResults so that Clean Files can delete old results from the testbed results file.
#
#   Version 3.17.10 - 10/7/26 - Ron Lockwood
#    Save a backup copy of the testbed file to Output\testbed-file-history before the first write, and stop rewriting the file just to read it.
#
#   Version 3.17.9 - 10/5/26 - Ron Lockwood
#    Write an ATTENTION comment before the tests element of the testbed file pointing the user to the Testbed Editor instead of hand editing the XML in XMLmind.
#
#   Version 3.17.8 - 10/5/26 - Ron Lockwood
#    Fixes #1604. Don't crash formatting a lexical unit whose headword has no homograph number; split off only the trailing digits as the homograph number.
#
#   Version 3.17.7 - 9/30/26 - Ron Lockwood
#    Read empty lexical unit elements from the testbed XML as '' instead of None so the Live Rule Tester's add-test check no longer asserts on a unit with no category.
#
#   Version 3.17.6 - 9/23/26 - Ron Lockwood
#    Added removal of a test from the testbed XML object and object list.
#
#   Version 3.17.5 - 9/1/26 - Ron Lockwood
#    Noted in the APERTIUM_LOG_FILE comment that the Live Rule Tester shares this constant.
#
#   Version 3.17.4 - 9/1/26 - Ron Lockwood
#    Return True from LexicalUnit.isWellFormed() for a well-formed unit instead of falling off the end, and default the lexical unit and test caches to None instead of a shared {}.
#
#   Version 3.17.3 - 9/1/26 - Ron Lockwood
#    Added a code description block at the top with an overview, key features and code structure.
#
#   Version 3.17.2 - 9/1/26 - Ron Lockwood
#    Lint fixes.
#
#   Version 3.17.1 - 8/31/26 - Ron Lockwood
#    Store which transfer rules fired for which lexical units of a test, added the Apertium log/rules-file parsing that finds them and pretty printed the testbed and testbed results files.
#
#   Version 3.17 - 8/26/26 - Ron Lockwood
#    Bumped version.
#
#   Version 3.16.2 - 7/28/26 - Ron Lockwood
#    Added lexicalUnitToHtml, which color-codes one lexical unit into an HTML string (reusing processLexicalUnit) so callers building their own HTML can drop in Source/Target-viewer-style colored lexical units.
#
#   Version 3.16.1 - 6/30/26 - Ron Lockwood
#    Fixes #1397. Shortened file paths shown in user messages with Utils.shortenPathForDisplay().
#
#   Version 3.16 - 6/9/26 - Laerke
#    Testbed improvements phase 1. Comment can now be added for a test.
#
#   Version 3.15.1 - 3/6/26 - Ron Lockwood
#    Upgraded to PyQt6 and Python 3.13.
#
#   Version 3.14.1 - 7/23/25 - Ron Lockwood
#    Fixes #1016. Repeat the expected result in the actual result column.
#
#   Version 3.14 - 5/29/25 - Ron Lockwood
#    Added localization capability.
#
#   Version 3.13.1 - 3/24/25 - Ron Lockwood
#    Reorganized to thin out Utils code.
#
#   Version 3.13 - 3/10/25 - Ron Lockwood
#    Bumped to 3.13.
#
#   Version 3.12.2 - 2/17/25 - Ron Lockwood
#    Better handling of angle brackets. Improved escaping reserved Apertium characters
#    by making sure the character is not already escaped. This avoids double-escaping.
#    Also a new parse string function to better find the lemma and symbols when 
#    escaped angle brackets are present.
#
#   Version 3.12.1 - 1/3/25 - Ron Lockwood
#    Fixes #241. Also fix if the lemma is something like 7.1, we have an empty lemma.
#
#   Version 3.12 - 11/2/24 - Ron Lockwood
#    Bumped to 3.12.
#
#   Version 3.11 - 9/5/24 - Ron Lockwood
#    Escape Apertium lemmas when writing the data stream to a file.
#    Unescape Apertium lemmas when coming from a file for user display.
#
#   Version 3.10.5 - 7/13/24 - Ron Lockwood
#    Fixes #668. The N.N wasn't being shown in the tooltip. Show it always.
#
#   2023 version history removed on 2/6/26
#
#   OVERVIEW (AI generated, then edited)
#
#   This file holds everything the testbed is made of: the classes that model the testbed and the testbed results log, the class that models a single lexical unit, and the functions that color code
#   a lexical unit into html. The four testbed modules are thin by comparison - Start Testbed, End Testbed and the Testbed Log Viewer are largely just orchestration over what is here, and the Live
#   Rule Tester's Add to Testbed button builds its test with these same classes. The color coding functions have spread well beyond the testbed and are now what the Live Rule Tester, the View
#   Source/Target Apertium Text tool and the transfer preview all use to display an Apertium data stream. See the design diagrams at: https://app.moqups.com/pNl8pLlTB6/view/page/a8dd9b3cb
#
#   WHAT A TEST IS
#
#   A test is a handful of source lexical units - normally one word or a short phrase - paired with the target text they are expected to produce. It is created in the Live Rule Tester, where the
#   user transfers and synthesizes those words, likes the result, and presses Add to Testbed. Running the testbed then feeds every test through the ordinary FLExTrans machinery and records what
#   each one actually produced this time, so that a rule change which quietly breaks something that was already working shows up as a failed test. Tests are changed or removed with the Testbed
#   Editor tool. The file can still be edited by hand in XMLmind XML Editor, but that is no longer the preferred way, so the file carries an ATTENTION comment saying so.
#
#   Besides its lexical units and its expected result, a test carries a uuid, the name of the source text the words came from, an is_valid flag with the reason when it is not valid, optionally a
#   comment the user wrote about it, and - filled in after a run - the actual result and the transfer rules that fired for it. The uuid is what ties a test in a run back to the test in the testbed
#   (the Testbed Log Viewer uses it to open the Testbed Editor at a test), so overwriteInTestbed() gives the updated test the id of the one it replaces.
#
#   THE TWO FILES
#
#   Two XML files are modeled here, both named by settings, and the second holds copies of the first:
#    - The testbed file (Testbed File setting) is the tests themselves, which the user builds up over time. Its shape is FLExTransTestbed / testbeds / testbed / tests / test, with each test holding
#      sourceInput / lexicalUnits / lexicalUnit elements and a targetOutput with expectedResult and actualResult. The testbed element carries a name; only the one named default is used for now, but
#      the level is there so that a user could one day keep several testbeds. The FLExTransTestbed element also carries source_direction, which is where right-to-left-ness comes from.
#    - The testbed results file (Testbed Results File setting) is the log of runs. Its shape is FLExTransTestbedResults / testbedResult, one testbedResult per run, stamped with a start and an end
#      date-time and holding a whole copy of the testbed as it stood when that run began. Newest goes first. Keeping a copy rather than a reference is what lets the log viewer show an old run
#      faithfully after the testbed itself has moved on. It is also why the file grows so large; Clean Files offers to delete the old runs through loadDatedTestbedResults() and
#      removeTestbedResults(), which work on the bare ElementTree rather than the object layers below, since building objects for every test of every run just to count dates would be slow.
#
#   THE OBJECT LAYERS
#
#   The classes mirror those two shapes, one class per level of nesting, each holding the ElementTree element for its level and a list of the objects for the level below:
#    - FlexTransTestbedFile - the testbed file. Reads it, or creates an empty structure when there isn't one yet (isNew/exists say which), and writes it back.
#    - FLExTransTestbedXMLObject - one testbed. Holds the test objects, and is where addToTestbed(), removeFromTestbed(), overwriteInTestbed() and validate() live.
#    - TestbedTestXMLObject - one test. Everything about a single test, described below.
#    - LexicalUnit - one lexical unit of a test.
#   and on the results side:
#    - FlexTransTestbedResultsFile - the results file, read or created the same way.
#    - FLExTransTestbedResultsXMLObject - all the runs. initTestResult() starts a new one, endTest() stamps the newest one as finished.
#    - TestbedResultXMLObject - one run: its start and end date-times, and the copy of the testbed taken when it started.
#   and below that it is FLExTransTestbedXMLObject again, since what a run holds is a testbed.
#
#   Several methods - dump(), extractResults(), getNumTests(), getFailedAndInvalid(), isRTL() - simply recurse down through those levels, each one summing or forwarding to the level below until it
#   reaches the tests. That is why Start Testbed can dump a whole run with one call and End Testbed can extract a whole run with another.
#
#   ONE TEST
#
#   TestbedTestXMLObject is where most of the detail sits. It can be built either way round: give it a list of LexicalUnit objects (plus the source text name, the synthesis result and optionally a
#   comment) and it builds the XML for a new test, or give it an existing test element and it builds the LexicalUnit list from that. The two directions are __createXMLStructureFromLUList() and
#   __createLUListFromXMLStructure(), and everything else works the same afterwards either way.
#
#   Its methods fall into a few groups. There are the straight accessors on the XML (getID, isValid, getOrigin, getExpectedResult, getActualResult, getComment and their setters). There are the
#   string forms of the test's lexical units - getLUString() plain, getFormattedLUString() as colored html, getApertiumString() as an Apertium data stream - each of which is just the matching
#   LexicalUnit method run over the list. There are dump() and extractResults(), the two halves of a run: dump() writes the Apertium form out on a line of its own with a dummy EOL lexical unit
#   appended so that a transfer rule matching at the end of one test can't run on into the next, and extractResults() reads one line back, strips that EOL off again (it comes back looking different
#   depending on whether STAMP or HermitCrab did the synthesis), collapses runs of spaces, and stores the line as the actual result normalized to decomposed unicode so that the comparison against
#   the expected result is fair. There is validate(), which asks a TestbedValidator whether every lexical unit still exists in the source FLEx project and marks the test invalid with a reason when
#   one doesn't - and sets a changed flag, so that the file only gets rewritten when a mark actually changed. validate() checks the lexical unit list built when the object was made, so a caller that
#   rewrites the test's lexicalUnit elements (the Testbed Editor's Save) must call refreshLexicalUnitList() first or it validates the old ones. And there are setAppliedRules() and getAppliedRules(), 
#   which store the rules that fired
#   for the test under an appliedRules element, each rule as its number, the comment that named it in the rules file, and the lexical units it matched written as an Apertium stream so that a lemma
#   containing a space survives the round trip. The comment is stored next to the number because the rules file goes on being edited: by the time someone reads the log, rule 18 may well be a
#   different rule than the one that fired here.
#
#   A LEXICAL UNIT AND ITS THREE FORMS
#
#   A LexicalUnit is a headword (with its homograph number), a sense number, a grammatical category and zero or more other tags - affix glosses, inflection features, classes. It too can be built
#   two ways: from an existing lexicalUnit element, or by parsing a string. A string containing a > is parsed as Apertium style (haus1.1<n><pl>) and anything else as plain text (haus1.1 n pl).
#   Sentence punctuation is the exception running through all of this: its category is sent and it has no sense number, so nearly every method has a branch for it.
#
#   Three methods turn one back into a string, and the plain and formatted ones are cached since the log viewer asks for them repeatedly:
#    - toString() - the plain form, which is what tests are compared by.
#    - toApertiumString() - ^haus1.1<n><pl>$, with reserved characters escaped, which is what gets dumped for a run. Pass escape=False for the unescaped form the Live Rule Tester works with, as
#      when a test is opened in it from the Testbed Log Viewer or Testbed Editor; the tester escapes the lemmas itself when it transfers, and matches the words against its unescaped text.
#    - toFormattedString() - the colored html form, with the homograph and sense numbers as a subscript.
#   isWellFormed() is the check that a parse produced something usable. LexicalUnitParser is the same thing for a whole string of several lexical units: it splits the string up and builds a
#   LexicalUnit from each piece - again Apertium style or plain text, and plain text is the awkward one, since with no ^ and $ to split on the only thing marking a boundary is the
#   homograph.sense number.
#
#   COLOR CODING
#
#   The bottom of the file is the display side, and it has nothing to do with the testbed classes above it - it is used anywhere FLExTrans shows an Apertium data stream to the user. Everything is
#   built as ElementTree span elements with an inline color style, which is what lets a QLabel render it:
#    - processLexicalUnit() is the usual entry point: parse one lexical unit into a lemma and its symbols, take the escaping back off, and hand it to colorInnerLU(). lexicalUnitToHtml() is the same
#      thing returning a string, for callers assembling html of their own.
#    - colorInnerLU() applies the scheme: black lemma, blue first symbol (the grammatical category), green symbols after it (affixes and features), the homograph and sense numbers as a subscript.
#      A lemma with an @ in front was not found by the tools, so the @ comes off and the lemma goes red; a first symbol of UNK means the tools didn't recognize the word at all, so the lemma goes
#      dark pink and the UNK itself pink. Punctuation is orange, applied by the callers rather than here.
#    - processChunkLexicalUnit() is the same thing in a second palette - purple lemma, darker blue category, brighter green affixes - for chunk data, which is what the interchunk and postchunk
#      stages of advanced transfer work on. The different palette is so that a glance tells chunk data from ordinary data.
#    - processAdvancedResults() lays out a whole line of chunk output, splitting it on the braces and bracketing each chunk's contents so that the nesting is visible.
#    - convertXMLEntryToColoredString() colors an entry read out of the bilingual lexicon rather than a data stream, and builds its html by hand so that spaces and hyphens can be made non-breaking -
#      it is used for tooltips, where a lexical unit wrapped across two lines would be unreadable.
#   parseString() underpins all of them. It splits a lexical unit into its lemma and its symbols, and is fussier than it looks: the symbols are only the run of <...> groups at the very end of the
#   string, since angle brackets are perfectly legal inside a lemma (escaped as \< and \>, but also bare, as in >><sent>).
#
#   READING THE APERTIUM LOG
#
#   Three functions read what the Apertium tools leave behind, and they are what let End Testbed and the Live Rule Tester say which rules fired. parseAppliedRulesLog() picks the "Applied rule N line
#   M" lines out of a log and returns the rule numbers along with the lexical units each rule saw; getTransferRuleInfo() reads a rules file for each rule's comment and pattern length; and
#   getSourceFormOfTraceLU() pulls the source half out of one unit of a trace line. Each has a long comment of its own covering the traps - which stage's lines to take, why a slash can't simply be
#   split on, and why the window of units the log prints is sometimes one unit longer than what the rule actually took.
#
#   HOW THE FILES ARE WRITTEN
#
#   Both files are indented one element per line before being written, with a tab per level, which is what XMLmind XML Editor produces when the user edits the testbed there - writing it the same way
#   keeps the file from being reformatted end to end each time it passes between the two. The testbed file additionally gets the XMLmind DOCTYPE line put back after the XML declaration, and gets
#   normalized on the way through: decomposed when it is read, since that is the form all the FLEx values are in, and composed or decomposed on the way out according to the Composed Characters
#   setting. It also gets an ATTENTION XML comment just before the tests element (where XMLmind displays it) pointing the user to the Testbed Editor. The comment is only in the tree while write()
#   runs, because the root element is what gets copied into the results file for each run, and ET.parse() drops comments on reading, so it never accumulates in the file.
#
#   BACKUP COPIES
#
#   The first time a FlexTransTestbedFile object writes the file, it saves a copy of the file as it was to Output\testbed-file-history first. The copy is named <stem>_<YYYY-MM-DD_HH-MM-SS>_<tag>.xml,
#   just like the copies RuleFileHistory keeps of the transfer rules, and the tag says what was about to overwrite it (editor save, test added, testbed run). Only Clean Files deletes these copies,
#   and only the old ones once the user agrees. Reading the
#   file normalizes it to NFD in memory, not on disk, so only write() ever changes the file and every change is preceded by a copy. It used to rewrite the file on every read.
#
#   CODE STRUCTURE
#
#   Top to bottom the file goes: the XML element and attribute name constants, TestForTester (the lexical units and origin of a test that the Testbed Log Viewer or Testbed Editor sends to the
#   Live Rule Tester), then the viewer color constants, then LexicalUnit and LexicalUnitParser, then the four testbed classes working upward
#   from a test to the file, then the same three levels for the results side and the two functions for deleting old results, then the Apertium log functions, and finally the color coding functions.
#
#   Two caches are worth knowing about. __luCache is shared down through a testbed so that the same lexical unit occurring in many tests becomes one shared LexicalUnit object, which is what keeps
#   opening a large log quick. __testCache alongside it was meant to do the same for whole tests but is currently disabled - the hash is hard coded to 0 and the line that would store an object is
#   commented out. A caller that doesn't supply a cache gets a fresh one of its own; the parameters default to None rather than to {}, since a {} default is evaluated once when the method is
#   defined and would hand every such caller the same dictionary for the life of the process.
#

import re
import os
import shutil
import xml.etree.ElementTree as ET
import uuid
import unicodedata
from datetime import datetime
from collections import namedtuple

import TestbedValidator
import ReadConfig
import Utils
import FTPaths
import RuleFileHistory

from PyQt6.QtCore import QCoreApplication, QDateTime

# Define _translate for convenience
_translate = QCoreApplication.translate

# Testbed XML constants
FLEXTRANS_TESTBED = 'FLExTransTestbed'
FLEXTRANS_TESTBED_RESULTS = 'FLExTransTestbedResults'
TESTBED_RESULT = 'testbedResult' 
START_DATE_TIME = 'startDateTime' 
END_DATE_TIME = 'endDateTime' 
TESTBEDS = 'testbeds' 
TESTBED = 'testbed' 
TESTS = 'tests' 
TEST = 'test' 
SOURCE_INPUT = 'sourceInput'
LEXICAL_UNITS = 'lexicalUnits'
LEXICAL_UNIT = 'lexicalUnit'
HEAD_WORD = 'headWord'        
SENSE_NUM = 'senseNum'        
GRAM_CAT = 'grammaticalCategoryTag'        
OTHER_TAGS = 'otherTags'        
TAG = 'tag'     
SENT = 'sent'   
SENT_TAG = '<'+SENT+'>'
TARGET_OUTPUT = 'targetOutput' 
EXPECTED_RESULT = 'expectedResult' 
ACTUAL_RESULT = 'actualResult' 
TGT_EXPECTED = TARGET_OUTPUT+'/'+EXPECTED_RESULT
TGT_ACTUAL = TARGET_OUTPUT+'/'+ACTUAL_RESULT
APPLIED_RULES = 'appliedRules'
APPLIED_RULE = 'appliedRule'
RULE_NUMBER = 'num'
RULE_COMMENT = 'comment'

# The text of the XML comment written just before the tests element of the testbed file, where XMLmind displays it
ATTENTION_TEXT = 'ATTENTION: The best way to edit this testbed is with the FLExTrans Testbed Editor tool, not by editing this file directly. '

# The folder under Output that a copy of the testbed file is saved in before FLExTrans overwrites it, and the tags saying what was about to overwrite it. Keep the tags short, lower case and free
# of spaces - they end up in a file name.
TESTBED_HISTORY_DIR_NAME = 'testbed-file-history'
TAG_BEFORE_WRITE        = 'before_write'
TAG_BEFORE_EDITOR_SAVE  = 'before_editor_save'
TAG_BEFORE_TEST_ADDED   = 'before_test_added'
TAG_BEFORE_TESTBED_RUN  = 'before_testbed_run'

SOURCE_DIRECTION = 'source_direction' 
TARGET_DIRECTION = 'target_direction' 
N_ATTRIB = 'n' 
ID = 'id' 
IS_VALID = 'is_valid' 
INVALID_REASON = 'invalidReason'
ORIGIN = 'origin' 
RTL = 'rtl' 
LTR = 'ltr' 
NA = 'n/a' 
YES = 'yes'
NO = 'no'
DEFAULT = 'default'
XML_DATETIME_FORMAT = '%Y-%m-%d %H:%M:%S'
XML_DATETIME_FORMAT_QT = 'yyyy-MM-dd hh:mm:ss' # Qt format for date time

# The dummy lexical unit that dump() adds to the end of every test line so that a transfer rule matching at the end of one test can't run on into the test on the next line.
EOL_LEXICAL_UNIT = 'EOL<eol>'

# A test sent to the Live Rule Tester from the Testbed Log Viewer or the Testbed Editor: its lexical units as an unescaped Apertium data stream (see toApertiumString), and its origin, the name of
# the text it came from, which the tester opens to find the test's words in.
TestForTester = namedtuple('TestForTester', ['lexicalUnits', 'origin'])

## Viewer constants
# Main color of the headwords
LEMMA_COLOR = '000000' #black
CHUNK_LEMMA_COLOR = 'FF00FF' #purple
# For grammatical category - always the 1st symbol
GRAM_CAT_COLOR = '0070C0' #blue
CHUNK_GRAM_CAT_COLOR = '0000FF' #darker blue
# The color of affixes or other things such as features, classes, etc.
AFFIX_COLOR = '00B050' #green
SUCCESS_COLOR = '00B050' #green
CHUNK_AFFIX_COLOR = '00E000' #darker green
# The color of non-sentence punctuation. Sentence punctuation will be in its
# own lexical item with <sent> as the category
PUNC_COLOR = 'D0802B' #orange
# Lemmas that have cat: UNK
UNKNOWN_LEMMA_COLOR = 'CC0066' #dark pink
# The color of UNK
UNKNOWN_CAT_COLOR = 'FF99FF' #pink
# The color of a target lemma that is not found (when an @ is there)
NOT_FOUND_COLOR = 'FF0000' #red
# The size of the subscript numbers in %. E.g. 50 means the subscripts will be 
# 50% as big as it normally would be (which is already smaller than normal text)
SUBSCRIPT_SIZE_PERCENTAGE = '60'

def getXMLEntryText(node):

    # Start with nodeText as the text part of the left node
    nodeText = node.text

    # But there is potentially more data. <b />'s which represent blanks might be there
    # Each b has a tail portion that needs to be concatenated to the nodeText
    for bElement in node.findall('b'):

        if bElement.tail:

            nodeText += ' ' + bElement.tail

    return nodeText

# Models a single FLExTrans lexical unit
# A lexical unit consists of a headword, a sense number, a grammatical category 
# and zero or more tags which could be affix glosses, inflection feature abbreviations, etc.
class LexicalUnit():
    # You initialize the class in two ways
    # 1) give a string and it parses it and sets the members
    # 2) give it a <lexicalUnit> xml object (ElementTree.Element) and it sets the members
    def __init__(self, str2Parse=None, luNode=None):
        self.__headWord = None
        self.__senseNum = None
        self.__gramCat = None
        self.__otherTags = []
        self.__badly_formed = False 
        self.__formatedString = None
        self.__plainString = None
        
        if str2Parse != None:
            self.__inStr = str2Parse
            self.__parse()
        elif luNode != None:
            self.__luNode = luNode
            self.__unpackXML()
    def getHeadWord(self):
        return self.__headWord
    def getSenseNum(self):
        return self.__senseNum
    def getGramCat(self):
        return self.__gramCat
    def getOtherTags(self):
        return self.__otherTags
    def isWellFormed(self):
        if self.__badly_formed == True:
            return False
        else:
            if self.__gramCat != SENT:
                # Do a detailed check of well-formedness
                if self.__headWord == None or self.__senseNum == None or self.__gramCat == None:
                    return False
                if len(self.__headWord) < 1 or len(self.__senseNum) < 1 or len(self.__gramCat) < 1:
                    return False
                # Check homograph #
                if not self.__headWord[-1].isdigit():
                    return False
                # Check senseNum
                if not self.__senseNum.isdigit():
                    return False

        # Nothing above objected, so it's well formed. Note this used to fall off the end returning None here, which worked only because every caller compares against False.
        return True

    def toString(self):
        
        if self.__plainString == None:

            # A well-formed lexical unit always has a headword and category; callers check isWellFormed() before using it
            assert self.__headWord is not None and self.__gramCat is not None

            ret_str = self.__headWord

            if self.__gramCat != SENT:

                assert self.__senseNum is not None

                ret_str += '.' + self.__senseNum

            ret_str += ' ' + self.__gramCat
            
            for tag in self.__otherTags:
                ret_str += ' ' + tag
                
            self.__plainString = ret_str
            
        return self.__plainString
    
    def toFormattedString(self, rtl = False):
        
        if self.__formatedString == None:

            # A well-formed lexical unit always has a headword and category; callers check isWellFormed() before using it
            assert self.__headWord is not None and self.__gramCat is not None

            # Create an element
            p = ET.Element('span')

            # Split off the homograph number - the run of digits at the end of the headword. It may be missing: sent punctuation has none, and neither does a headword in an invalid test
            # (e.g. one typed or edited by hand as "Computer"). Only trailing digits count, so a headword with digits inside it, like "B2B1", splits into "B2B" and "1". re.RegexFlag.A = ASCII-only digits.
            lemmaMatch = re.fullmatch(r'(.*?)(\d*)', self.__headWord, flags=re.RegexFlag.A)

            # fullmatch can't fail here since both groups may be empty
            assert lemmaMatch is not None

            lexeme, homographNum = lemmaMatch.groups()

            # Output the lexeme
            span = outputLUSpan(p, LEMMA_COLOR, lexeme, rtl)

            # Output the subscript homograph # and sense # (if they exist)
            if self.__gramCat != SENT:

                assert self.__senseNum is not None

                addSubscript(span, homographNum+'.'+self.__senseNum)
            
            # Check for RTL
            if rtl == True:
                # prepend the RTL marker
                symb = '\u200F' + self.__gramCat
            else:
                symb = self.__gramCat
            
            # output the symbol
            outputLUSpan(p, GRAM_CAT_COLOR, ' '+symb, rtl)
            
            for tag in self.__otherTags:
            
                # Check for RTL
                if rtl == True:
                    # prepend the RTL marker
                    symb = '\u200F' + tag
                else:
                    symb = tag
                
                # output the symbol
                outputLUSpan(p, AFFIX_COLOR, ' '+symb, rtl)
            
            self.__formatedString = ET.tostring(p, encoding='unicode')
        else:
            pass
            
        return self.__formatedString
    
    def toApertiumString(self, escape=True):

        # A well-formed lexical unit always has a headword and category; callers check isWellFormed() before using it
        assert self.__headWord is not None and self.__gramCat is not None

        # Escape reserved characters with a backslash, unless the caller wants the headword as it is (the Live Rule Tester escapes it itself when it transfers)
        if escape:

            ret_str = '^' + Utils.escapeReservedApertChars(self.__headWord)
        else:
            ret_str = '^' + self.__headWord

        if self.__gramCat != SENT:

            assert self.__senseNum is not None

            ret_str += '.' + self.__senseNum

        # Add grammatical category as a tag
        ret_str += '<' + self.__gramCat + '>'

        # Add the rest of the tags
        for tag in self.__otherTags:
            ret_str += '<' + tag + '>'

        ret_str += '$'

        return ret_str
    
    def __parse(self):
        if re.search('>', self.__inStr):
            self.__parseApertiumStyle()
        else:    
            self.__parsePlainText()
            
    def __unpackXML(self):

        # ElementTree reads an empty element such as <grammaticalCategoryTag /> as text None, not ''. That happens when a lexical unit with an empty value (e.g. a word with no
        # category) is saved to the testbed and read back, so turn None into '' here; otherwise toString() and friends fail on the round-tripped lexical unit.
        self.__headWord = self.__getChildText(HEAD_WORD)
        self.__senseNum = self.__getChildText(SENSE_NUM)
        self.__gramCat = self.__getChildText(GRAM_CAT)

        otherTagsNode = self.__luNode.find(OTHER_TAGS)

        if otherTagsNode is not None:

            for tagNode in list(otherTagsNode):

                self.__otherTags.append(tagNode.text or '')

    # Return the text of the named child of the lexical unit node, or '' if the child is missing or empty
    def __getChildText(self, childName):

        childNode = self.__luNode.find(childName)

        if childNode is None:

            return ''

        return childNode.text or ''

    def __parseApertiumStyle(self):
        
        # Split off the symbols from the lemma in the lexical unit
        lemma, tokens = parseString(self.__inStr)

        # If we have less than 1 item, it's badly_formed. We need at least a lemma plus it's gramm. category
        if len(tokens) < 1:
            self.__badly_formed = True
            return
        
        # gram. cat. is the first one
        self.__gramCat = tokens.pop(0)
        
        # if sentence punctuation, don't assign sense number
        if self.__gramCat != SENT:
            myResult = lemma.split('.')
            if len(myResult) != 2:
                self.__badly_formed = True
                return 
            else:
                (self.__headWord, self.__senseNum) = myResult
        else:
            self.__headWord = lemma
        
        self.__otherTags = tokens
        
    def __parsePlainText(self):
        
        tokens = re.split(' ',  self.__inStr)
        
        # If we have less than 1 item, it's badly_formed. We need at least a lemma plus it's gramm. category
        if len(tokens) < 1:
            self.__badly_formed = True
            return    
        
        # lemma (e.g. haus1.1) is the first one
        lemma = tokens.pop(0)
        
        # gram. cat. is the next one
        self.__gramCat = tokens.pop(0)
        
        # split off the sense #
        myResult = lemma.split('.')
        if len(myResult) != 2:
            self.__badly_formed = True
            return 
        else:
            (self.__headWord, self.__senseNum) = myResult
            
        self.__otherTags = tokens

# This class helps you to parse multiple lexical units in a string
# into LexicalUnit objects        
# It contains a list of LexicalUnit objects
class LexicalUnitParser():
    
    def __init__(self, string2Parse):
        self.__inputStr = string2Parse
        self.__badly_formed = False
        self.__lexUnitList = []
        self.__parse()
    
    def isWellFormed(self):
        return not self.__badly_formed    
    def __parse(self):
        if re.search('>', self.__inputStr):
            self.__parseApertiumStyle()
        else:    
            self.__parsePlainText()
    
    def __parseApertiumStyle(self):
        myStr = self.__inputStr
        
        luStr = Utils.split_compounds(myStr)
        
        tokens = re.split(r'\^|\$', luStr)
        
        # If we have less than 2 tokens, there is something wrong. It may mean there are no ^$ delimiters
        if len(tokens) < 2:
            self.__badly_formed = True
            return
        
        # process pairs of tokens (white space and lexical unit)
        # we only care about the 2nd item in the pair, the lexical unit
        for j in range(0,len(tokens)-1,2):
    
            lu = LexicalUnit(tokens[j+1])
            if lu.isWellFormed() == False:
                self.__badly_formed = True
                return
            self.__lexUnitList.append(lu)
        
    def __parsePlainText(self):
        myStr = self.__inputStr
        
        # Split on the . that's between homograph # and sense #
        # We'll get something like: ['ich1', '1 pro lieben2', '2 v 1/3SG dich3', '44 pro suf1 suf2']
        tokens = re.split(r'\.', myStr)

        # Initialize headword so it's always bound; the first token (i == 0) sets it before the later iterations use it
        headword = ''

        # Go through the tokens
        for i, tok in enumerate(tokens):
            
            # first one is just the headword
            if i == 0:
                # save the headword
                headword = tok
                
            # last one - everything but the headword which we get from the previous save of headword
            elif i == len(tokens)-1:
                
                # build the lu
                luStr = headword+'.'+tok
                
                # initialize a Lexical unit object with the string
                lu = LexicalUnit(luStr)
                
                # check if it's valid
                if lu.isWellFormed() == False:
                    self.__badly_formed = True
                    return 
                
                # Add it to the list
                self.__lexUnitList.append(lu)
                
            else: # not first or last - use the saved headword and add the current token
                #   except for the last word which is the next headword
                
                # separate on space  
                subTokens = re.split(' ', tok)

                # build the lu
                luStr = headword+'.'+' '.join(subTokens[0:-1])
                
                # save the headword
                headword = subTokens[-1]
                
                # initialize a Lexical unit object with the string
                lu = LexicalUnit(luStr)
                
                # check if it's valid
                if lu.isWellFormed() == False:
                    self.__badly_formed = True
                    return 
                
                # Add it to the list
                self.__lexUnitList.append(lu)
        
        if len(self.__lexUnitList) == 0:
            self.__badly_formed = True
                
    def getLexicalUnits(self):
        return self.__lexUnitList 

# It contains a list of LexicalUnit objects
class TestbedTestXMLObject():
    # You can initialize this class in two ways:
    # 1) Give it a list of LexicalUnit objects + origin + synthesis result and it creates the testbed XML object
    # 2) Give it a <test> XML object (ElementTree.Element) and it initializes the LexicalUnit List
    def __init__(self, luList=None, origin=None, synthResult=None, testNode=None, luCache=None, comment=None):

        self.__luList = luList
        self.__origin = origin
        self.__synthResult = synthResult
        self.__testNode = testNode
        self.__testChanged = False
        self.__actResult = None
        self.__expResult = None

        # Give ourselves a cache of our own when the caller didn't supply one to share. This defaulted to {} before, which is evaluated once when the method is defined, so every caller that left
        # it out shared one dictionary for the life of the process instead of getting a fresh one.
        self.__luCache = luCache if luCache is not None else {}

        self.__comment = comment
        
        # If no lexical unit object list is given, create it
        if luList == None:
            self.__createLUListFromXMLStructure()
        else:
            self.__createXMLStructureFromLUList()
            
    def getFailedAndInvalid(self):
        invalidCount = 0
        failedCount = 0
        
        if self.isValid():
            if self.getExpectedResult() != self.getActualResult():
                failedCount = 1
        else:
            invalidCount = 1
    
        return (failedCount, invalidCount)
    
    def getLexicalUnitList(self):
        return self.__luList

    def refreshLexicalUnitList(self):

        # Rebuild the lexical unit list from the test's lexicalUnit elements as they stand now, for a caller that has rewritten them (the Testbed Editor's Save) and is about to validate().
        # The shared cache can't be used: it is keyed on headword, sense and tags but not the category, so a test whose category alone was edited would get the old LexicalUnit back.
        # Give this test a fresh cache of its own instead; the other tests keep the shared one, and their LexicalUnit objects still match their unchanged XML.
        self.__luCache = {}
        self.__createLUListFromXMLStructure()

    def __createLUListFromXMLStructure(self):
        self.__luList = []

        # This is only called when a test node was given to the constructor, and a <test> element always has the source input / lexical units structure
        assert self.__testNode is not None

        sourceInputNode = self.__testNode.find(SOURCE_INPUT)
        assert sourceInputNode is not None

        lexicalUnitsNode = sourceInputNode.find(LEXICAL_UNITS)
        assert lexicalUnitsNode is not None

        # Go through all the lexical units
        for luNode in list(lexicalUnitsNode):

            # A <lexicalUnit> element always has these child elements
            headWordNode = luNode.find(HEAD_WORD)
            senseNumNode = luNode.find(SENSE_NUM)
            otherTagsNode = luNode.find(OTHER_TAGS)
            assert headWordNode is not None and senseNumNode is not None and otherTagsNode is not None

            # Do hash on headword + sense number + tags concatenated (don't need gramm. cat since x1.1 will generally have same gramm. cat)
            tags = ''.join([x.text or '' for x in list(otherTagsNode)])
            myHash = hash(tuple((headWordNode.text, senseNumNode.text, tags)))
            
            # See if this hash value is in the cache and if so use it.
            if myHash in self.__luCache:
                
                lu = self.__luCache[myHash]
            else:
                lu = LexicalUnit(None, luNode) # 1st param is str2parse
                self.__luCache[myHash] = lu
                
            self.__luList.append(lu)
            
    def __createXMLStructureFromLUList(self):

        # This is only called when the constructor was given a lexical unit list, and the origin always comes along with it
        assert self.__luList is not None and self.__origin is not None

        self.__testNode = ET.Element(TEST)
        self.__testNode.attrib[ID] = str(uuid.uuid4())
        self.__testNode.attrib[IS_VALID] = YES
        sourceInput = ET.SubElement(self.__testNode, SOURCE_INPUT)
        sourceInput.attrib[ORIGIN] = self.__origin
        lexicalUnitsXML = ET.SubElement(sourceInput, LEXICAL_UNITS)
        
        for lu in self.__luList:
            lexicalUnitXML = ET.Element(LEXICAL_UNIT)
            lexicalUnitsXML.append(lexicalUnitXML)
            headWord = ET.SubElement(lexicalUnitXML, HEAD_WORD)
            headWord.text = lu.getHeadWord()
            senseNum = ET.SubElement(lexicalUnitXML, SENSE_NUM)
            grammaticalCategoryTag = ET.SubElement(lexicalUnitXML, GRAM_CAT)
            grammaticalCategoryTag.text = lu.getGramCat()
            
            if grammaticalCategoryTag.text != SENT:       
                senseNum.text = lu.getSenseNum()
            else:
                senseNum.text = NA
            
            otherTags = ET.SubElement(lexicalUnitXML, OTHER_TAGS)
            for myTag in lu.getOtherTags():
                tag = ET.Element(TAG)
                otherTags.append(tag)
                tag.text = myTag
        
        targetOutput = ET.SubElement(self.__testNode, TARGET_OUTPUT)
        expectedResult = ET.SubElement(targetOutput, EXPECTED_RESULT)
        expectedResult.text = self.__synthResult
        ET.SubElement(targetOutput, ACTUAL_RESULT)
        if self.__comment:
            comment = ET.SubElement(self.__testNode, "comment")
            comment.text = self.__comment
    
    def getID(self):
        return self.getTestNode().attrib[ID]

    def isValid(self):

        if self.getTestNode().attrib[IS_VALID] == YES:
            return True

        return False

    def getOrigin(self):

        # A <test> element always has a <sourceInput> child
        sourceInputNode = self.getTestNode().find(SOURCE_INPUT)
        assert sourceInputNode is not None

        return sourceInputNode.attrib[ORIGIN]

    def getExpectedResult(self):

        if self.__expResult == None:

            # A <test> element always has the target output / expected result structure
            expectedNode = self.getTestNode().find(TGT_EXPECTED)
            assert expectedNode is not None

            self.__expResult = expectedNode.text

        return self.__expResult

    def getActualResult(self):

        if self.__actResult == None:

            # A <test> element always has the target output / actual result structure
            actualNode = self.getTestNode().find(TGT_ACTUAL)
            assert actualNode is not None

            self.__actResult = actualNode.text

        return self.__actResult

    def setActualResult(self, myStr):

        # A <test> element always has the target output / actual result structure
        actualNode = self.getTestNode().find(TARGET_OUTPUT+'/'+ACTUAL_RESULT)
        assert actualNode is not None

        actualNode.text = myStr

    # Record which transfer rules fired for this test, in the order they fired. appliedRuleList is a list of (rule number, rule comment, lexical unit list) tuples - the rule's sequential number in the
    # transfer rules file, the comment that names it there, and the lexical units the rule matched. The comment is stored along with the number because the rules file goes on being edited after a
    # test run, so by the time someone looks at this result in the log viewer, rule 18 may well be a different rule than the one that fired here.
    def setAppliedRules(self, appliedRuleList):

        # Throw away what an earlier extraction of this same result put here, so re-running the extraction doesn't pile up duplicates.
        oldNode = self.getTestNode().find(APPLIED_RULES)

        if oldNode is not None:
            self.getTestNode().remove(oldNode)

        if not appliedRuleList:
            return

        appliedRulesNode = ET.SubElement(self.getTestNode(), APPLIED_RULES)

        for ruleNum, ruleComment, luList in appliedRuleList:

            appliedRuleNode = ET.SubElement(appliedRulesNode, APPLIED_RULE)
            appliedRuleNode.attrib[RULE_NUMBER] = str(ruleNum)
            appliedRuleNode.attrib[RULE_COMMENT] = ruleComment

            # Write the lexical units as an Apertium stream (^...$ around each one) so that a lemma containing a space - a multiword entry such as "ji ber ve yeke1.1<adv>" - can still be told apart
            # from its neighbors when the list is read back.
            appliedRuleNode.text = ' '.join(['^' + lu + '$' for lu in luList])

    # The reverse of setAppliedRules: the rules that fired for this test as a list of (rule number, rule comment, lexical unit list) tuples. A test from before this was recorded - or one no rule
    # fired for - gives back an empty list.
    def getAppliedRules(self):

        appliedRuleList = []
        appliedRulesNode = self.getTestNode().find(APPLIED_RULES)

        if appliedRulesNode is None:
            return appliedRuleList

        for appliedRuleNode in list(appliedRulesNode):

            luList = re.findall(r'\^(.*?)\$', appliedRuleNode.text if appliedRuleNode.text else '')
            appliedRuleList.append((appliedRuleNode.get(RULE_NUMBER, ''), appliedRuleNode.get(RULE_COMMENT, ''), luList))

        return appliedRuleList

    def getTestNode(self):

        # __init__ always leaves the test node set - either the node that was passed in or the one built from the lexical unit list - so this also narrows the Optional type for the methods above
        assert self.__testNode is not None

        return self.__testNode

    def getComment(self):
        node = self.getTestNode().find("comment")
        return node.text if node is not None else ""

    def setComment(self, text):

        node = self.getTestNode().find("comment")

        if node is None:

            node = ET.SubElement(self.getTestNode(), "comment")

        node.text = text
    # Convert all the lexical units into one string
    def getLUString(self):
        ret_str = ''

        # __init__ always leaves the lexical unit list set - either the list that was passed in or the one built from the XML structure
        assert self.__luList is not None

        for lu in self.__luList:
            ret_str += ' ' + lu.toString()

        return ret_str.strip()

    # Return colorized html form of all LUs
    def getFormattedLUString(self, rtl=False):
        ret_str = ''

        # __init__ always leaves the lexical unit list set - either the list that was passed in or the one built from the XML structure
        assert self.__luList is not None

        for lu in self.__luList:
            ret_str += ' ' + lu.toFormattedString(rtl)

        return ret_str.strip()

    def getApertiumString(self, escape=True):
        ret_str = ''

        # __init__ always leaves the lexical unit list set - either the list that was passed in or the one built from the XML structure
        assert self.__luList is not None

        for lu in self.__luList:
            myStr = lu.toApertiumString(escape)
            if re.search(SENT_TAG, myStr):
                ret_str += myStr
            else:
                ret_str += ' ' + myStr
            
        return ret_str.strip()
    
    # See if this object is equal to another object in terms of the lexical unit portion
    def equalLexUnits(self, myTestObj):
        localLUString = self.getLUString()
        cmpLUString = myTestObj.getLUString()
        
        if localLUString == cmpLUString:
            return True
        
        return False 

    def getInvalidReason(self):
        testNode = self.getTestNode()
        if INVALID_REASON in testNode.attrib:
            return testNode.attrib[INVALID_REASON]
        return ''
    
    def validate(self, myValidator):
        markInvalid = False
        reasonChanged = False
        
        testNode = self.getTestNode()

        if testNode.attrib[IS_VALID] == YES:
            prevInvalidFlag = True
        else:
            prevInvalidFlag = False

        # __init__ always leaves the lexical unit list set - either the list that was passed in or the one built from the XML structure
        assert self.__luList is not None

        for lu in self.__luList:
            
            # any one invalid lexical unit means the test is invalid
            if myValidator.isValid(lu) == False:
                
                # get the reason it was invalid
                reason = myValidator.getInvalidReason()
                
                # see if the reason it was invalid changed
                if reason != self.getInvalidReason():
                    reasonChanged = True
                    
                markInvalid = True
                break
        
        # See if we have a different value from before
        if markInvalid == prevInvalidFlag or reasonChanged:
            
            self.__testChanged = True
            
            if markInvalid:
                testNode.attrib[IS_VALID] = NO
                testNode.attrib[INVALID_REASON] = reason
            else:
                testNode.attrib[IS_VALID] = YES
                testNode.attrib[INVALID_REASON] = ''
    
    def didTestChange(self):
        return self.__testChanged
       
    def getTest(self):
        
        LUStr = self.getLUString()
        ResultStr = self.getExpectedResult()
        
        return [LUStr, ResultStr]
             
    def dump(self, f_out):
        
        # each test goes on its own line. Add a dummy EOL lexical unit so that
        # transfer rules don't go to the next line unintentially 
        f_out.write(self.getApertiumString() + ' ^' + EOL_LEXICAL_UNIT + '$\n')

    def extractResults(self, f_out):
        
        try:
            # each test goes on its own line
            line = f_out.readline()
        except:
            raise ValueError(_translate("Testbed", 'No more lines to read in the synthesis file.'))
        
        # Remove the dummy EOL lexical unit at the end. STAMP results.
        line = re.sub(r' @*EOL', '', line)
        
        # Remove the dummy EOL lexical unit at the end. HermitCrab results.
        line = re.sub(r' %0%\^@EOL<EOL>\$%', '', line)
        
        # Remove multiple spaces
        line = re.sub(r'\s{2,}', ' ', line)
        line = line.rstrip()

        # Convert to decomposed unicode for comparison. When we read in the file testbed
        # We did the same. For some reason this wasn't needed for STAMP output, but seems to be needed for HermitCrab
        line = unicodedata.normalize('NFD', line)

        self.setActualResult(line)
        return 1
    
# Models the top-level testbed XML object        
# It contains a list of TestXMLObjects 
class FLExTransTestbedXMLObject():
    # You can create this class in two ways:
    # 1) initialize a new one which creates the basic structure without test elements
    # 2) initialize from an existing XML node which fills out everything including a list of TestXMLObjects 
    def __init__(self, root, direction):
        self.__rootNode = root
        self.__TestXMLObjectList = []
        self.__direction = direction
        self.__testbedChanged = False
        self.__testCache = {}
        self.__luCache = {}
        self.__failedAndInvalid = None
        
        # if new (tree==None), create the structure down to the tests node
        if root == None:
            self.__initBasicStructure()
            
        # else we assume we have a full structure create a list of test nodes
        else:
            self.__direction = self.__rootNode.attrib[SOURCE_DIRECTION] # direction passed in is ignored
            self.__testsNode = self.__getTestsNode()
            self.__createTestXMLObjectList()
    
    def __initBasicStructure(self):
        self.__rootNode = ET.Element(FLEXTRANS_TESTBED)
        self.__rootNode.attrib[SOURCE_DIRECTION] = self.__direction
        testbeds = ET.SubElement(self.__rootNode, TESTBEDS)
        testbed = ET.SubElement(testbeds, TESTBED)
        testbed.attrib[N_ATTRIB] = DEFAULT
        self.__testsNode = ET.SubElement(testbed, TESTS)
    
    def getFailedAndInvalid(self):
        
        if self.__failedAndInvalid == None:
                
            tot_failed = 0
            tot_invalid = 0
            for test in self.__TestXMLObjectList:
                (failed, invalid) = test.getFailedAndInvalid()
                tot_failed += failed
                tot_invalid += invalid
            
            self.__failedAndInvalid = (tot_failed, tot_invalid)
            
        return self.__failedAndInvalid
            
    def getNumTests(self):
        return len(self.__TestXMLObjectList)
        
    def getRoot(self):
        return self.__rootNode
    
    def getDirection(self):
        return self.__direction
    
    def addToTestbed(self, newTestObj):
        newNode = newTestObj.getTestNode()
        self.__testsNode.append(newNode)

    def removeFromTestbed(self, testObj):
        testNode = testObj.getTestNode()
        self.__testsNode.remove(testNode)
        self.__TestXMLObjectList.remove(testObj)
    
    def overwriteInTestbed(self, oldTestObj, newTestObj):
        # get the id for the old test
        oldId = oldTestObj.getID()
        
        # loop through all the tests until we get a match
        for i, testNode  in enumerate(list(self.__testsNode)):
            # when we find it, remove it and replace with the new
            currId = testNode.attrib[ID]
            if currId == oldId:
                newNode = newTestObj.getTestNode()

                # The new test is the same test updated, so give it the old test's id rather than the new one it was built with. The id is how a test in a testbed run (in the
                # testbed results file) is matched to the test in the testbed, e.g. when the Testbed Log Viewer opens the Testbed Editor at the test the user selected.
                newNode.attrib[ID] = oldId
                self.__testsNode.insert(i, newNode)
                self.__testsNode.remove(testNode)
                break
            
    def __getTestsNode(self):
        # For now we assume just one testbed (named 'default')
        # In the future we will support a user selected testbed or testbeds
        testsNode = self.__rootNode.find(TESTBEDS+'/'+TESTBED+'/'+TESTS)

        # A testbed file always has the testbeds/testbed/tests structure
        assert testsNode is not None

        return testsNode
    
    def getTestXMLObjectList(self):
        return self.__TestXMLObjectList
    
    def __createTestXMLObjectList(self):
        # loop through all the tests 
        for testNode in list(self.__testsNode):
            
            # Make a hash key based on expected result text plus # lexical units
            #numLexUnits = len(testNode.findall('./'+SOURCE_INPUT+'/'+LEXICAL_UNITS+'/'+LEXICAL_UNIT))
            #targetNode = testNode.find(TARGET_OUTPUT)
            myHash = 0#  hash(tuple((targetNode.find(EXPECTED_RESULT).text, targetNode.find(ACTUAL_RESULT).text, numLexUnits)))
            
            # See if this hash value is in the cache and if so use it.
            if myHash in self.__testCache:
                
                newTestXMLObj = self.__testCache[myHash]
            else:
                # Initialize a result object and add it to the list
                newTestXMLObj = TestbedTestXMLObject(None, None, None, testNode, self.__luCache) # luList=None, origin=None, synthResult=None
                #self.__testCache[myHash] = newTestXMLObj
                
            self.__TestXMLObjectList.append(newTestXMLObj)
    
    def validate(self, DB, report):
        
        myValidator = TestbedValidator.TestbedValidator(DB, report)
        
        for testXMLObj in self.__TestXMLObjectList:
            testXMLObj.validate(myValidator)
            if testXMLObj.didTestChange() == True:
                self.__testbedChanged = True
    
    def didTestbedChange(self):
        return self.__testbedChanged
    
    def dump(self, f_out):
        
        for obj in self.__TestXMLObjectList:     
            obj.dump(f_out)
        
        # return the number of tests dumped
        return(len(self.__TestXMLObjectList))    

    def getTestsList(self):
        
        myTestsList = []
        
        for obj in self.__TestXMLObjectList:     
            test = obj.getTest()
            myTestsList.append(test)
        
        # return the list
        return(myTestsList)    

    def extractResults(self, f_out):
        total = 0
        
        for obj in self.__TestXMLObjectList:     
            total += obj.extractResults(f_out)
        
        return total    

    def isRTL(self):    
        
        if self.getDirection() == RTL:
            return True
        return False

def getTestbedHistoryDir():
    '''Return the folder that saved copies of the testbed file go in. A function rather than a constant so that FTPaths.OUTPUT_DIR is read when a copy is saved, not when this module is imported.'''

    return os.path.join(FTPaths.OUTPUT_DIR, TESTBED_HISTORY_DIR_NAME)

def saveTestbedHistoryCopy(testbedPath, tag):
    '''Save a copy of the testbed file in the testbed file history folder, named <stem>_<date>_<time>_<tag><extension> just like the copies RuleFileHistory makes of the transfer rules file. Returns
       (path of the copy, error message). The path is None and the message empty when there is no file to copy yet. This never raises, so the caller can treat the copy as best effort.'''

    if not testbedPath or not os.path.isfile(testbedPath):

        return None, ''

    stem, extension = os.path.splitext(os.path.basename(testbedPath))
    destPath = os.path.join(getTestbedHistoryDir(), f'{stem}_{datetime.now().strftime(RuleFileHistory.STAMP_FORMAT)}_{tag}{extension}')

    # A full disk or a locked folder gives the caller a message to report instead of stopping the write the user actually asked for
    try:
        os.makedirs(getTestbedHistoryDir(), exist_ok=True)
        shutil.copy2(testbedPath, destPath)

    except OSError as err:

        return None, str(err)

    return destPath, ''

# Models the testbed XML file.
# It creates the XML file if it doesn't exist.
class FlexTransTestbedFile():
    def __init__(self, direction, report):

        self.__isNew = False
        self.__report = report

        # Set once a copy of the testbed file has been saved, so that an object written several times (e.g. Save clicked repeatedly in the Testbed Editor) only saves a copy before the first write
        self.__historyCopySaved = False

        configMap = ReadConfig.readConfig(report)
        if not configMap:
            raise ValueError()
    
        self.__testbedPath = ReadConfig.getConfigVal(configMap, ReadConfig.TESTBED_FILE, report)
        if not self.__testbedPath:
            raise ValueError()
        
        # Get the composed characters setting
        composed = ReadConfig.getConfigVal(configMap, ReadConfig.COMPOSED_CHARACTERS, report)
        if not composed:
            raise ValueError()
        
        if composed == 'y':
            
            self.composed = True
        else:
            self.composed = False
            
        # check if the file exists
        if os.path.exists(self.__testbedPath) == False:
            
            # we will create it
            self.__isNew = True
            self.__XMLObject = FLExTransTestbedXMLObject(None, direction)
            myRoot = self.__XMLObject.getRoot()
            self.__testbedTree = ET.ElementTree(myRoot)
        else:
            try:
                # Open the testbed file. utf-8-sig drops a byte order mark if there is one, which ET.fromstring() would otherwise reject as text before the XML declaration.
                f = open(self.__testbedPath, encoding='utf-8-sig')
                fileText = f.read()
                f.close()

            except:
                raise ValueError(_translate("Testbed", "The testbed file: {filePath} could not be read or written.").format(filePath=Utils.shortenPathForDisplay(self.__testbedPath)))

            # Convert the text to decomposed form. All the FLEx values are decomposed so standardize on NFD when we read it in. This is done in memory rather than by rewriting the file, so just
            # opening the testbed never changes it on disk - only write() does, and that saves a copy of the file first.
            fileText = unicodedata.normalize('NFD', fileText)

            try:
                self.__testbedTree = ET.ElementTree(ET.fromstring(fileText))
            except:
                raise ValueError(_translate("Testbed", "The testbed file: {filePath} is invalid.").format(filePath=Utils.shortenPathForDisplay(self.__testbedPath)))

            self.__XMLObject = FLExTransTestbedXMLObject(self.__testbedTree.getroot(), direction)

    def getFLExTransTestbedXMLObject(self):
        return self.__XMLObject
    
    def isNew(self):
        return self.__isNew
    
    def exists(self):
        return not self.__isNew
    
    def validate(self, DB, report):
        
        self.__XMLObject.validate(DB, report)
        
        # Only rewrite the testbed XML file if there was a change
        if self.__XMLObject.didTestbedChange() == True:

            self.write(TAG_BEFORE_TESTBED_RUN)

    def write(self, historyTag=TAG_BEFORE_WRITE):

        # __init__ raises a ValueError if the testbed path setting is missing, so by the time write() can be called the path is always set
        assert self.__testbedPath is not None

        # Before the first write, save a copy of the file as it stands in Output\testbed-file-history. historyTag says what is about to overwrite it. Clean Files offers to delete old copies;
        # the user can also prune the folder by hand. A copy that can't be saved is only a warning - it mustn't throw away the changes the user is saving.
        if not self.__historyCopySaved:

            self.__historyCopySaved = True
            copyPath, errorMsg = saveTestbedHistoryCopy(self.__testbedPath, historyTag)

            if not copyPath and errorMsg and self.__report:

                self.__report.Warning(_translate("Testbed", "A backup copy of the testbed file could not be saved. The error was: {errorText}").format(errorText=errorMsg))

        # Put an XML comment just before the tests element steering anyone who opens the file in XMLmind toward the Testbed Editor. That's the spot where XMLmind displays it. ET.parse() drops
        # comments when the file is read back in, so it never accumulates. It's only in the tree for the duration of the write, since the root is also what gets copied into the results file.
        testbedNode = self.__testbedTree.find(TESTBEDS + '/' + TESTBED)
        attentionNode = ET.Comment(ATTENTION_TEXT)

        if testbedNode is not None:

            testbedNode.insert(0, attentionNode)

        # Indent the tree before writing so the testbed comes out one element per line instead of as a single enormous line. A tab per level is what XMLmind uses when the user edits the testbed
        # there, so writing it the same way here keeps the file from being reformatted end to end every time it passes between the two.
        ET.indent(self.__testbedTree, space='\t')

        self.__testbedTree.write(self.__testbedPath, encoding='utf-8', xml_declaration=True)

        # Take the ATTENTION comment back out now that it's written
        if testbedNode is not None:

            testbedNode.remove(attentionNode)

        # Re-open the testbed file
        f = open(self.__testbedPath, encoding='utf-8')
        lines = f.readlines()
        f.close()
        
        # Convert the file to composed or decomposed as set in the config file.
        for i in range(0, len(lines)):
            
            if self.composed == True:
                
                lines[i] = unicodedata.normalize('NFC', lines[i])
            else:
                lines[i] = unicodedata.normalize('NFD', lines[i])
                
        # Add the DOCTYPE declaration
        lines.insert(1, '<!DOCTYPE FLExTransTestbed PUBLIC "-//XMLmind//DTD FLExTransTestbed//EN" "FLExTransTestbed.dtd">\n')
        f = open(self.__testbedPath, 'w', encoding='utf-8')
        f.writelines(lines)
        f.close()

# Models the result part of the XML structure for a results log
# It contains a list of FLExTransTestbedXMLObject's
class TestbedResultXMLObject():
    # You can initialize this class in two ways:
    # 1) Give just a parent element and it creates an empty <result> element for the parent
    # 2) Give it a <result> XML object (ElementTree.Element) and it initializes the testbed object list from the testbed xml elements.
    # luCache and testCache are accepted for the sake of the callers that pass them down, but nothing here uses them - the caching happens a level down, in FLExTransTestbedXMLObject. They default
    # to None rather than {} so that callers leaving them out don't all share one dictionary, which is what a {} default would give them.
    def __init__(self, parentNode, rootNode=None, luCache=None, testCache=None):

        self.__rootNode = rootNode
        self.__testbedXMLObjList = []
        
        if rootNode == None:
            self.__rootNode = ET.Element(TESTBED_RESULT)
            
            # The new <result> element alwasy goes at the top
            parentNode.insert(0, self.__rootNode)
            
        else:
            for testbedNode in list(rootNode):
                # create a testbed object and add it to the list
                testbedXMLObj = FLExTransTestbedXMLObject(testbedNode, None) # direction is None
                self.__testbedXMLObjList.append(testbedXMLObj)
    
    def getFLExTransTestbedXMLObjectList(self):
        return self.__testbedXMLObjList
    
    def getRoot(self):

        # __init__ always leaves the root node set - either the <result> element that was passed in or the new one it creates - so this also narrows the Optional type for the methods below
        assert self.__rootNode is not None

        return self.__rootNode

    def getStartDateTime(self):
        return self.getRoot().attrib[START_DATE_TIME]

    def getEndDateTime(self):
        return self.getRoot().attrib[END_DATE_TIME]
        
    def getFailedAndInvalid(self):
        tot_failed = 0
        tot_invalid = 0
        for testbed in self.__testbedXMLObjList:
            (failed, invalid) = testbed.getFailedAndInvalid()
            tot_failed += failed
            tot_invalid += invalid
        return (tot_failed, tot_invalid)
    
    def getNumTests(self):
        total = 0
        for testbed in self.__testbedXMLObjList:
            total += testbed.getNumTests()
        return total
    
    def isIncomplete(self):

        if self.getRoot().attrib[END_DATE_TIME] == '':
            return True

        return False

    def endTest(self):
        self.getRoot().attrib[END_DATE_TIME] = QDateTime.currentDateTime().toString(XML_DATETIME_FORMAT_QT)

    def startTest(self, testbedXMLObj):
        self.getRoot().attrib[START_DATE_TIME] = QDateTime.currentDateTime().toString(XML_DATETIME_FORMAT_QT)
        self.getRoot().attrib[END_DATE_TIME] = ''

        # add the <FLExTransTestbed> element below the <testResult> element
        self.getRoot().append(testbedXMLObj.getRoot())
        
        # add the testbed object to the internal list
        self.__testbedXMLObjList.append(testbedXMLObj)
    
    def dump(self, f_out):
        total = 0
        for obj in self.__testbedXMLObjList:
            total += obj.dump(f_out)
        
        return total
    
    def extractResults(self, f_out):
        total = 0
        for obj in self.__testbedXMLObjList:
            total += obj.extractResults(f_out)
        
        return total

    def isRTL(self):    
        for obj in self.__testbedXMLObjList:
            if obj.isRTL():
                return True
        return False
    
# Models the testbed results top XML element        
# It contains a list of TestResultXMLObjects 
class FLExTransTestbedResultsXMLObject():
    # You can create this class in two ways:
    # 1) initialize a new one which creates the basic structure without result elements
    # 2) initialize from an existing XML node which fills out everything including a list of TestbedResultXMLObjects 
    def __init__(self, root=None):
        self.__rootNode = root
        self.__resultXMLObjList = []
        self.__luCache = {}
        self.__testCache = {}
        if root == None:
            self.__rootNode = ET.Element(FLEXTRANS_TESTBED_RESULTS)
        else:
            self.__createTestbedResultXMLObjectList()
    
    def getTestbedResultXMLObjectList(self):
        return self.__resultXMLObjList
    
    def initTestResult(self, testbedXMLObj):
        
        # create a new result object and set the start time and give it a blank end time
        resultXMLObj = TestbedResultXMLObject(self.__rootNode, None, None)
        resultXMLObj.startTest(testbedXMLObj)
        
        # new results are always put at the top of the list
        self.__resultXMLObjList.insert(0, resultXMLObj)
    
    def endTest(self):
        # get the top result object and set the end time 
        self.__resultXMLObjList[0].endTest() 
        
    def getRoot(self):
        return self.__rootNode
    
    def __createTestbedResultXMLObjectList(self):

        # This is only called when a root node was given to the constructor
        assert self.__rootNode is not None

        # loop through all the result objects
        for resultNode in list(self.__rootNode):

            # initialize a result object and add it to the list
            newResultXMLObj = TestbedResultXMLObject(None, resultNode, self.__luCache, self.__testCache)
            self.__resultXMLObjList.append(newResultXMLObj)

    def dump(self, f_out):
        # dump the testbed contents from the topmost result object
        return self.__resultXMLObjList[0].dump(f_out)

    def initializedTestMissing(self):
        
        # See if there are any results objects
        if len(self.__resultXMLObjList) < 1:
            return True
        
        resultObj = self.__resultXMLObjList[0]
        resultNode = resultObj.getRoot()
        
        # We expect the end date-time to be '' when a result is ready
        # to have its actual results filled in
        if len(resultNode.attrib[END_DATE_TIME]) < 1:
            return False
        return True
    
    def extractResults(self, f_out):
        # check that there was a test started
        if self.initializedTestMissing() == True:
            return 0
        else:
            return self.__resultXMLObjList[0].extractResults(f_out)
        
    def isRTL(self):
        
        for result in self.__resultXMLObjList:
            if result.isRTL():
                return True
        return False

# Models the results log XML file.
# It creates the XML file if it doesn't exist.
class FlexTransTestbedResultsFile():
    def __init__(self, report):

        configMap = ReadConfig.readConfig(report)
        if not configMap:
            raise ValueError()
    
        resultsPath = ReadConfig.getConfigVal(configMap, ReadConfig.TESTBED_RESULTS_FILE, report)
        if not resultsPath:
            raise ValueError()
        
        self.__resultsPath = resultsPath

        if os.path.exists(resultsPath) == False:
            
            self.__XMLObject = FLExTransTestbedResultsXMLObject()
            myRoot = self.__XMLObject.getRoot()
            self.__testbedResultsTree  = ET.ElementTree(myRoot)
        else:
            try:
                self.__testbedResultsTree = ET.parse(resultsPath)
            except:
                raise ValueError(_translate("Testbed", "The testbed results file: {resultsPath} is invalid.").format(resultsPath=Utils.shortenPathForDisplay(resultsPath)))

            self.__XMLObject = FLExTransTestbedResultsXMLObject(self.__testbedResultsTree.getroot())
    
    def getResultsXMLObj(self):
        return self.__XMLObject
    
    def write(self):

        # Indent the whole tree before writing so that the results file comes out one element per line rather than as a single enormous line.
        ET.indent(self.__testbedResultsTree, space='\t')

        self.__testbedResultsTree.write(self.__resultsPath, encoding='utf-8', xml_declaration=True)

def loadDatedTestbedResults(resultsPath):
    '''Read the testbed results file and return (tree, list of (start datetime, testbedResult element)), one pair per run, for Clean Files to pick the old runs from. A run whose start date-time
       can't be read is left out of the list, so it can never be picked for deletion. Returns (None, []) when there is no results file yet. Raises ValueError if the file can't be parsed.'''

    if not resultsPath or not os.path.isfile(resultsPath):

        return None, []

    try:
        resultsTree = ET.parse(resultsPath)

    except ET.ParseError:

        raise ValueError(_translate("Testbed", "The testbed results file: {resultsPath} is invalid.").format(resultsPath=Utils.shortenPathForDisplay(resultsPath)))

    datedResults = []

    for resultNode in resultsTree.getroot().findall(TESTBED_RESULT):

        try:
            startedAt = datetime.strptime(resultNode.attrib.get(START_DATE_TIME, ''), XML_DATETIME_FORMAT)

        except ValueError:

            continue

        datedResults.append((startedAt, resultNode))

    return resultsTree, datedResults

def removeTestbedResults(resultsTree, resultNodes, resultsPath):
    '''Remove the given testbedResult elements from the results tree that loadDatedTestbedResults() returned and write the file back, indented the same way FlexTransTestbedResultsFile.write()
       does it. Raises OSError if the file can't be written.'''

    resultsRoot = resultsTree.getroot()

    for resultNode in resultNodes:

        resultsRoot.remove(resultNode)

    ET.indent(resultsTree, space='\t')

    # Write a temporary file next to the real one and then swap it in, so that a write that fails part way through (a full disk, say) leaves the user's results file as it was instead of truncated.
    tempPath = resultsPath + '.tmp'
    resultsTree.write(tempPath, encoding='utf-8', xml_declaration=True)
    os.replace(tempPath, resultsPath)

# The name of the log file the Apertium tools write their rule trace to. The makefile in the Build folder sends apertium-transfer's standard error there (and, when advanced transfer is turned on,
# appends the interchunk and postchunk traces to the same file). The Live Rule Tester's makefile uses the same name for its transfer stage, so that module takes the name from here rather than
# defining it again - see LOG_FILE in LiveRuleTesterTool.py.
APERTIUM_LOG_FILE = 'apertium_log.txt'

# The three Apertium tools that write "Applied rule" lines to a log, one per stage of transfer. Which of them a given log holds depends on how the tools were run: the FLExTrans build sends all
# three stages to the same apertium_log.txt, while the Live Rule Tester runs one stage at a time and gives each its own log file.
APERTIUM_TRANSFER_TOOL = 'apertium-transfer'
APERTIUM_INTERCHUNK_TOOL = 'apertium-interchunk'
APERTIUM_POSTCHUNK_TOOL = 'apertium-postchunk'

# The units in a trace line are separated by a space, but a lemma can itself contain spaces (a multiword entry such as "ji ber ve yeke1.1<adv>"), so splitting on whitespace alone would tear those
# apart. A lexical unit always ends with a tag, and a chunk - what the interchunk and postchunk stages work on - always ends with a closing brace, so split only where a space follows one of those.
# Inside a chunk the units are separated by "$ ^" instead, which this deliberately leaves alone: a chunk stays whole.
TRACE_LU_SEPARATOR_RE = re.compile(r'(?<=[>}])\s+')

# Pull the source form out of one lexical unit of a trace line - the part ahead of the slash that separates it from the target form, as in lieben1.1<v><1/3SG>/aelska1.1<v><1/3SG>. The separator
# can't be found by simply splitting on the first slash: a slash is perfectly legal inside a tag, since a grammatical category or feature the user named with a slash (1/3SG here) becomes a tag as
# it stands, and a slash inside a lemma is escaped with a backslash (see Utils.escapeReservedApertChars). So walk the text and stop at the first slash that is neither escaped nor inside a tag.
def getSourceFormOfTraceLU(luChunk):

    insideTag = False
    escaped = False

    for charPos, myChar in enumerate(luChunk):

        if escaped:
            escaped = False

        elif myChar == '\\':
            escaped = True

        elif myChar == '<':
            insideTag = True

        elif myChar == '>':
            insideTag = False

        elif myChar == '/' and not insideTag:
            return luChunk[:charPos]

    return luChunk

# Return what we need to know about each rule in an Apertium transfer rules file, as a map of rule number to a (comment, pattern length) pair. The rules are numbered the way apertium-transfer
# numbers them in its log: from 1, in the order they appear in <section-rules>. The comment is the one that names the rule in the file, or an empty string if it has none. The pattern length is
# how many lexical units the rule matches, which is simply the number of <pattern-item> elements in its <pattern>; it's what lets a caller tell the words a rule really took from the one extra
# word the log prints after them. A file that can't be read or parsed gives back an empty map rather than an error - the rule numbers from the log are still worth showing on their own.
def getTransferRuleInfo(rulesFilePath):

    ruleInfo = {}

    try:
        rulesRoot = ET.parse(rulesFilePath).getroot()

    except:
        return ruleInfo

    rulesSection = rulesRoot.find('section-rules')

    if rulesSection is None:
        return ruleInfo

    for ruleNum, ruleNode in enumerate(list(rulesSection), start=1):

        patternNode = ruleNode.find('pattern')
        patternLength = len(list(patternNode)) if patternNode is not None else 0

        ruleInfo[ruleNum] = (ruleNode.get(RULE_COMMENT, ''), patternLength)

    return ruleInfo

# Return every rule application recorded in an Apertium log, in the order the rules fired, as a list of (rule number, unit list) pairs. A unit is the source form of one lexical unit, or one whole
# chunk for the interchunk and postchunk stages. toolName says which stage's lines to pick out - a log can hold more than one, and each stage numbers its rules against its own rules file (tr.t1x,
# tr.t2x or tr.t3x), so mixing them would name rules from the wrong file; pass None to take every stage's lines, which is what a log holding a single stage wants.
#
# A trace line looks like this:
#   apertium-transfer: Applied rule 18 line 1 Bav1.1<n><m>/xyz1.1<n><m> ji1.1<prep>/abc1.1<prep>
# The number after "rule" is the rule's sequential position in the rules file. The "line" number is where the rule sits in that file rather than a line of the text being translated, so it says
# nothing about which sentence is being worked on and is skipped over here.
#
# Note the window of units is not always only what the rule took: apertium reads one unit past a match to find out the match is over, and prints that one too, so a window is either exactly as long
# as the rule's pattern or one longer. Trimming it needs the pattern length from the rules file, so that is left to the caller (see getTransferRuleInfo). A log that isn't there (the tools may never
# have been run, or the Build folder was cleaned out) gives back an empty list.
def parseAppliedRulesLog(logFilePath, toolName=APERTIUM_TRANSFER_TOOL):

    logEntries = []

    # Anchor the pattern on the tool that wrote the line, unless the caller wants them all.
    toolPrefix = re.escape(toolName) + ': ' if toolName else ''
    appliedRuleRE = re.compile(toolPrefix + r'Applied rule (\d+) line \d+ (.+)')

    try:
        # Read the log a line at a time rather than all at once - translating a whole book leaves a log of many megabytes, of which only the handful of lines matched below are of any interest.
        with open(logFilePath, encoding='utf-8') as logFile:

            for logLine in logFile:

                matchObj = appliedRuleRE.search(logLine)

                if matchObj is None:
                    continue

                # Break the window into lexical units and keep the source form of each one.
                luList = []

                for luChunk in TRACE_LU_SEPARATOR_RE.split(matchObj.group(2).strip()):

                    sourceLU = getSourceFormOfTraceLU(luChunk).strip()

                    if sourceLU:

                        luList.append(sourceLU)

                if luList:

                    logEntries.append((int(matchObj.group(1)), luList))

    # No log to read (the Apertium tools may never have been run, or the Build folder was cleaned out), or it gave out part way through - either way, hand back whatever was gathered.
    except:
        pass

    return logEntries

# Create a span element and set the color and text
def outputLUSpan(parent, color, text_str, rtl):
    
    span = ET.Element('span')
    parent.append(span)
    span.attrib['style'] = 'color:#' + color
    
    # Check for RTL
    if rtl == True:
        
        # prepend the RTL marker
        text_str = '\u200F'+text_str
        
    span.text = text_str
    
    return span

def addSubscript(span, num):
    
    sub = ET.Element('sub')
    sub.attrib['style'] = 'font-size:' + SUBSCRIPT_SIZE_PERCENTAGE + '%'
    span.append(sub)
    sub.text = num
        
def colorInnerLU(lemma, symbols, parent_element, rtl, show_unk):

    # Split off the homograph_num.sense_num (if present; sent punctuation won't have it)
    lemma_parts = re.split(r'(\d+\.\d+)', lemma, flags=re.RegexFlag.A) # last item is empty, re.RegexFlag.A=ASCII only match
    
    # Check for an @
    if lemma_parts[0] and lemma_parts[0][0] == '@':
        # color it red for not found
        lexeme_color = NOT_FOUND_COLOR
        
        # remove the @
        lemma_parts[0] = lemma_parts[0][1:]
        
    # if the first symbol is UNK, use a special lemma color
    elif len(symbols) > 0 and symbols[0] == 'UNK':
        lexeme_color = UNKNOWN_LEMMA_COLOR
    else:
        lexeme_color = LEMMA_COLOR
    
    # Output the lexeme
    span = outputLUSpan(parent_element, lexeme_color, lemma_parts[0], rtl)
    
    # Output the subscript
    if len(lemma_parts) > 1:
        addSubscript(span, lemma_parts[1])
    
    # Loop through the symbols
    for i, symb in enumerate(symbols):
        # Check for unknown category
        if symb == 'UNK':
            symbol_color = UNKNOWN_CAT_COLOR
            
            if show_unk == False:
                # skip this symbol in the output
                continue
        elif i == 0:
            symbol_color = GRAM_CAT_COLOR
        else:
            symbol_color = AFFIX_COLOR
        
        # Check for RTL
        if rtl == True:
            # prepend the RTL marker
            symb = '\u200F' + symb
        
        # output the symbol
        outputLUSpan(parent_element, symbol_color, ' '+symb, rtl)

def parseString(inputStr):
    """
    Parse a string into main part and symbols using regex.
    Symbols are defined as content between < and > at the end of the string.
    The main part can contain escaped brackets \\< and \\>.
    
    Args:
        inputStr (str): Input string to parse
        
    Returns:
        tuple: (mainPart, listOfSymbols)
        
    Examples:
        >>> parseString("abc<zx><uv>")
        ('abc', ['zx', 'uv'])
        >>> parseString("abc\\<def\\><zx>")
        ('abc\\<def\\>', ['zx'])
        >>> parseString(">><sent>")
        ('>>', ['sent'])
        >>> parseString("\\>\\><sent>")
        ('\\>\\>', ['sent'])
        >>> parseString("d\\>a<b>c<zx><uv>")
        ('d\\>a<b>c', ['zx', 'uv'])
        >>> parseString("d<<c<zx><uv>")
        ('d<<c', ['zx', 'uv'])
    """
    # Need a string without at least trailing spaces.
    newIn = inputStr.strip()
    
    # Find all matches from the string
    allMatches = list(Utils.reFindSymbols.finditer(newIn))
    
    # If no matches found, return original string and empty list
    if not allMatches:
        return newIn, []
    
    # Check if the matches are consecutive at the end
    symbolList = []
    lastPosition = len(newIn)
    
    # Process matches from right to left
    for match in reversed(allMatches):

        if match.end() == lastPosition:

            # This is a valid symbol at the end
            symbolList.insert(0, match.group()[1:-1])  # Remove < and >
            lastPosition = match.start()
        else:
            # Stop when we find a non-consecutive match
            break
    
    mainPart = newIn[:lastPosition]

    # If the lu ends in a space add a space 'symbol'
    # We're doing this because that's what the old code did and other functions expect this.
    # Without it, the display in the LRT doesn't have spaces between displayed LUs.
    if inputStr[-1] == ' ':
        
        symbolList.append(' ')

    return mainPart, symbolList

# Split a compound from one lexical unit containing multiple words to multiple
def processLexicalUnit(lu_str, parent_element, rtl, show_unk):
    
    # Split off the symbols from the lemma in the lexical unit
    lemma, symbols = parseString(lu_str)

    # Remove the slash in front of reserved characters. We really only need this for displaying the
    # Execution log, but I think it doesn't hurt for other contexts.
    lemma = Utils.unescapeReservedApertChars(lemma)
    
    colorInnerLU(lemma, symbols, parent_element, rtl, show_unk)

def lexicalUnitToHtml(lu_str, rtl=False, show_unk=False):
    '''Color-code a single lexical unit - the text between the ^ and $ of an Apertium stream token, e.g. "book1.1<n><pl><gen>" - into an HTML string, using the very same lemma/category/
    affix coloring the Source/Target viewer applies (processLexicalUnit). A throwaway <span> is used as the parent so the produced child spans can be serialized on their own; the result is
    ready to drop into a larger HTML document (for example, coloring the lexical units a model writes into an AI rule explanation) without re-implementing any of the coloring rules here.'''

    parent = ET.Element('span')
    processLexicalUnit(lu_str, parent, rtl, show_unk)

    return ET.tostring(parent, encoding='unicode', method='html')

def processChunkLexicalUnit(lu_str, parent_element, rtl):
    
    # Split off the symbols from the lemma in the lexical unit
    lemma, symbols = parseString(lu_str)

    # if the first symbol is UNK, use a special lemma color
    if len(symbols) > 0 and symbols[0] == 'UNK':
        
        lexeme_color = UNKNOWN_LEMMA_COLOR
    else:
        lexeme_color = CHUNK_LEMMA_COLOR
    
    # Output the lexeme
    outputLUSpan(parent_element, lexeme_color, lemma, rtl)
    
    # Loop through the symbols
    for i, symb in enumerate(symbols):
        
        # Check for unknown category
        if symb == 'UNK':
            
            symbol_color = UNKNOWN_CAT_COLOR
            
        elif i == 0:
            
            symbol_color = CHUNK_GRAM_CAT_COLOR
        else:
            symbol_color = CHUNK_AFFIX_COLOR
        
        # Check for RTL
        if rtl == True:
            
            # prepend the RTL marker
            symb = '\u200F' + symb
        
        # output the symbol
        outputLUSpan(parent_element, symbol_color, ' '+symb, rtl)

# Format advanced (chunk) output with color coding.
# This function is used in 3 places. 
# 1) for showing transfer results in the Live Rule Tester
# 2) for displaying lines with the View Source/Target Apertium Text Tool
# 3) for displaying apertium log results. This one uses a stripped down version of the function.
# we need the dummy parameter for use in the LRT processLogLines function
def processAdvancedResults(targetOutput, pElem, RTLflag, dummy=True, punctuationPresent=False):            
        
        # Split off the advanced stuff that precedes the brace {
        # parsing: '--^ch_xx<ABC>{^hello1.1<excl>$ ^Ron1.1<Prop>$}$~~ ^ch_yy<Z>{^yo1.1<n>$}$++'
        # gives: ['--^ch_xx<ABC>', '^hello1.1<excl>$ ^Ron1.1<Prop>$', '$~~ ^ch_yy<Z>', '^yo1.1<n>$', '$++']
        tokens = re.split(r'{|}', targetOutput)
        
        # process pairs of tokens
        for i in range(0, len(tokens)-1): # skip the last one for now
            
            tok = tokens[i]
        
            # the even # elements are the advanced stuff
            if i%2 == 0:
                
                chunk = tok
                
                if punctuationPresent:
                    
                    # remove the $ from the advanced part
                    tok = re.sub(r'\$', '', tok)
                    
                    # split on ^ and output any punctuation
                    [punc, chunk] = re.split(r'\^', tok)
                
                    # don't put out anything when it's a default chunk
                    if re.search('^default', chunk):
                        continue
                
                    # TODO: not sure if we have punctuation in the the live rule tester. Might not need a lot of this code
                    # First, put out the punctuation. If the punctuation is null, put
                    # out a space. Except if it's the first punctuation and it null.
                    if len(punc) > 0:
                        
                        outputLUSpan(pElem, PUNC_COLOR, punc, RTLflag)
                    
                    elif i > 0:
                        
                        outputLUSpan(pElem, PUNC_COLOR, ' ', RTLflag)
                        
                # Now put out the chunk part
                processChunkLexicalUnit(chunk, pElem, RTLflag)
                
                # Put out a [ to surround the normal lex. unit
                outputLUSpan(pElem, CHUNK_LEMMA_COLOR, ' [', RTLflag)

            # process odd # elements -- the normal stuff (that was within the braces)
            else:
                
                # parse the lexical units. This will give us tokens before, between 
                # and after each lu. E.g. ^hi1.1<n>$, ^there2.3<dem><pl>$ gives
                #                         ['', 'hi1.1<n>', ', ', 'there2.3<dem><pl>', '']
                subTokens = re.split(r'\^|\$', tok)
                
                # process pairs of tokens (punctuation and lexical unit)
                for j in range(0, len(subTokens)-1, 2):
                    
                    myStr = ''
                    
                    if punctuationPresent:
                        
                        # First, put out the punctuation. If the punctuation is null, put
                        # out a space. Except if it's the first punctuation and it null.
                        if len(subTokens[j]) > 0:
                            
                            outputLUSpan(pElem, PUNC_COLOR, subTokens[j], RTLflag)
                        else:
                            # we need a preceding space if we are not within brackets
                            if re.search('^default', chunk) is not None:
                                
                                myStr = ' '
                    else:
                        # Put a space between LUs inside the braces
                        if j > 0:

                            myStr = ' '
                                    
                    outputLUSpan(pElem, PUNC_COLOR, myStr, RTLflag)
                    
                    # parse the lexical unit and add the elements needed to the list item element
                    processLexicalUnit(subTokens[j+1], pElem, RTLflag, True)
                    
                # process last subtoken for the stuff inside the {}
                if len(subTokens[-1]) > 0:
                    
                    outputLUSpan(pElem, PUNC_COLOR, subTokens[-1], RTLflag)
                
                # Put out a closing ] if it wasn't a default chunk
                if re.search('^default', chunk) is None:
                    
                    outputLUSpan(pElem, CHUNK_LEMMA_COLOR, ']', RTLflag)

def convertXMLEntryToColoredString(entryElement, isRtl):
    
    fullLemma = getXMLEntryText(entryElement)
    
    # Create a <p> html element
    paragraph_element = ET.Element('p')
    
    # Collect all the symbols
    symbols = []
    for symbol in entryElement.findall('s'):
        
        # the symbol looks like: <s n="pro" />, so get the 'n' attribute
        if 'n' in symbol.attrib:
            
            symbols.append(symbol.attrib['n'])

    colorInnerLU(fullLemma, symbols, paragraph_element, isRtl, show_unk=True)
    
    retStr = '<p>'
    
    # Instead of using toString, build the string manually, this way we can substitute
    # in the text portion stuff for better display
    for spanEl in paragraph_element:
        
        retStr += f'<{spanEl.tag} '
        
        for key, val in spanEl.attrib.items():
            
            retStr += f'{key}="{val}" '
            
        retStr += 'style="white-space: nowrap;"'
        retStr += f'>'

        # outputLUSpan always gives the span a text string
        assert spanEl.text is not None

        # substitute a space with a non-breaking space and a hypen with a non-breaking hyphen
        textPart = re.sub(' ', '&nbsp;', spanEl.text)
        textPart = re.sub('-', '&#8209;', textPart)
        
        retStr += textPart

        # If we have a sub-element which will be the 1.1 numeric thing
        if len(spanEl) > 0:

            retStr += ET.tostring(spanEl[0], encoding='unicode')
        
        retStr += f'</{spanEl.tag}>'

    retStr += '</p>'
    
    return retStr