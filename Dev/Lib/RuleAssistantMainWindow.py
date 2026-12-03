#
#   RuleAssistantMainWindow.py
#
#   Matthew Lee, Ron Lockwood - original Java version by Andy Black
#   SIL International
#   September 2023
#
#   Version 3.17.3 - 12/3/26 - Ron Lockwood
#    Fixes #1672. Show the test data page with setHtml() like the rule tree, instead of loading it as a file, so it doesn't show as a black box.
#
#   Version 3.17.2 - 12/1/26 - Ron Lockwood
#    Fixes #1657. Affix menu actions now work on the word that owns the clicked affix, not on the last word clicked.
#
#   Version 3.17.1 - 12/1/26 - Ron Lockwood
#    Fixes #1673. Change number now renumbers only the clicked word (as in Java); added the code description block.
#
#   Version 3.17 - 8/26/26 - Ron Lockwood
#    Bumped version.
#
#   Version 3.16.28 - 8/24/26 - Ron Lockwood
#    Fixes #1449. Leave the Test in LRT button enabled when the Rule Assistant was launched from the Live Rule Tester, so all the buttons behave the same no matter how the tool was started.
#
#   Version 3.16.27 - 7/25/26 - Ron Lockwood
#    Fixes #1447. Select the affected rule after duplicating, inserting, moving, or deleting a rule, instead of always jumping back to the first rule.
#
#   Version 3.16.26 - 7/25/26 - Ron Lockwood
#    Fixes #1450. Added tooltips to the Save, Save & Write, and Save & Write All buttons explaining how they differ.
#
#   Version 3.16.25 - 7/24/26 - Ron Lockwood
#    Fixes #1456. Renamed the word/affix/rule 'Duplicate' context-menu items to 'Copy' and gave a copied rule a unique 'X - Copy' style name via the shared Utils.makeUniqueName algorithm.
#
#   Version 3.16.24 - 7/13/26 - Ron Lockwood
#    Fixes #1432. Splitter handles can no longer drag a pane completely shut (setChildrenCollapsible(False) on all three splitters).
#
#   Version 3.16.23 - 7/9/26 - Ron Lockwood
#    Fixes #1407. Selected rule in the rule list now shows white text (over the highlight background), matching the split feature grid.
#
#   Version 3.16.22 - 6/30/26 - Ron Lockwood
#    Fixes #1397. Shortened the help-file path shown in messages with Utils.shortenPathForDisplay() (added import Utils).
#
#   Version 3.16.21 - 6/19/26 - Ron Lockwood
#    Fix Edit category not saving: update the owning word's wordCategory (what the XML is written from), not just the category constituent's display name.
#
#   Version 3.16.20 - 6/19/26 - Ron Lockwood
#    Fix the literal ampersand on the Save & Write / Save & Write All buttons (Qt eats a single & as a mnemonic; the .ui now uses &&); the LRT message-box buttons reuse the .ui button labels so the wording lives in one place.
#
#   Version 3.16.19 - 6/19/26 - Ron Lockwood
#    Affix context menu: move Insert feature below the insert-new prefix/suffix block, matching the word menu's layout.
#
#   Version 3.16.18 - 6/19/26 - Ron Lockwood
#    Fix Edit unmarked: look up the feature's real values from the full feature list, not the chooser list whose single-value in-use entry shadowed it.
#
#   Version 3.16.17 - 6/19/26 - Ron Lockwood
#    Feature chooser shows a space after the colon (e.g. "gender: pl"); strip spaces from the value before storing so the XML stays unspaced.
#
#   Version 3.16.16 - 6/19/26 - Ron Lockwood
#    Features-in-use: stop deduping by name so the single-value in-use entries (e.g. gender:α) show at the top of the feature chooser.
#
#   Version 3.16.15 - 6/18/26 - Ron Lockwood
#    Hoist all the scattered inline imports (RAutils names, deepcopy) up to the top-of-file import block.
#
#   Version 3.16.14 - 6/18/26 - Ron Lockwood
#    Share one helper for match/value assignment across edit/insert-feature handlers (word and affix insert now Greek-aware too).
#
#   Version 3.16.13 - 6/18/26 - Ron Lockwood
#    Edit feature: put a Greek agreement variable on the match attribute (not value) when the chosen value is Greek.
#
#   Version 3.16.12 - 6/17/26 - Ron Lockwood
#    Add a horizontal splitter between the rule information pane and the example data web view; save/restore its position.
#
#   Version 3.16.11 - 6/17/26 - Ron Lockwood
#    Save/restore the two splitter positions; stop marking a rule dirty while loading it (no false save prompt).
#
#   Version 3.16.10 - 6/17/26 - Ron Lockwood
#    Default the window size to the .ui design geometry when none is saved (no hard-coded default size).
#
#   Version 3.16.9 - 6/17/26 - Ron Lockwood
#    Help button jumps to the Rule Assistant section (#sRuleAssist); widen message-box title padding to 180.
#
#   Version 3.16.8 - 6/17/26 - Ron Lockwood
#    Edit unmarked excludes Greek agreement variables and warns when no real feature values exist.
#
#   Version 3.16.7 - 6/17/26 - Ron Lockwood
#    Help button opens UserDoc; Edit unmarked picks from the feature's values; message boxes widened to show their titles.
#
#   Version 3.16.6 - 6/17/26 - Ron Lockwood
#    Fix type-checker errors: type selected constituents to their subclasses, guard Optional accesses, match closeEvent signature.
#
#   Version 3.16.5 - 6/16/26 - Ron Lockwood
#    Locate features/affixes/words by object identity, not dataclass value-equality, so edits act on the clicked item.
#
#   Version 3.16.4 - 6/16/26 - Ron Lockwood
#    Apply coding conventions; camelCase naming.
#
#   Version 3.16.3 - 6/15/26 - Ron Lockwood
#    Get the LRT button working.
#
#   Version 3.16.2 - 6/15/26 - Ron Lockwood
#    Fix logic for which feature to add to the list. Made same as Java version.
#
#   Version 3.16.1 - 6/15/26 - Ron Lockwood
#    Remove logging code.
#
#   Version 3.16 - 6/15/26 - Ron Lockwood
#    Refactored: widgets/layout now live in RuleAssistantWindow.ui (compiled to
#    RuleAssistantWindow.py as Ui_RuleAssistantWindow). This controller holds the
#    behavior and ties the generated UI to the model.
#
#   OVERVIEW (AI generated, then edited)
#
#   Controller for the Rule Assistant main window, the Python port of Andy Black's Java MainController (github.com/AndyBlack/ftrulegen). RuleAssistantPy.StartRuleAssistant creates the
#   window, waits for it to close, and then reads getResult() to decide whether to write transfer rules (one rule or all of them) and whether to launch the Live Rule Tester afterward.
#
#   THE WINDOW
#
#   The widgets live in Windows/RuleAssistantWindow.ui (compiled to Ui_RuleAssistantWindow). On the left is the list of rules; on the right are the rule's name, description, permutations
#   and overwrite settings, the rule tree, and the example-data page. The two QWebEngineViews are created here in code rather than in the .ui, to keep their lazy initialization.
#
#   THE RULE TREE AND CONTEXT MENUS
#
#   The tree of the current rule (source phrase → target phrase) is HTML produced by WebPageProducer and shown in a QWebEngineView. Clicking a box in it goes through a QWebChannel to
#   WebPageInteractor (in RAutils), which calls processItemClickedOn() with an id like "w.5". The first letter says what was clicked (word, category, feature, affix) and the number finds the
#   constituent in the rule. That object is stored as the "selected" word/category/feature/affix, and the matching context menu is shown. Every menu handler acts on that selected object.
#
#   TRAPS
#
#   - Constituents are @dataclasses, so == compares field values. A duplicated word or affix is value-equal to its original, so list.index()/in/remove can find the wrong one. Always find the
#     clicked object by identity (_indexByIdentity, _findPhraseContainingWord).
#   - The selected word is not the clicked affix's word. _selectedWord is only set when a word box is clicked, so the affix handlers must use the word that owns the affix
#     (_wordOwningSelectedAffix). Using _selectedWord put a new suffix on whichever word had been clicked last (issue #1657).
#   - Word numbers tie a target word to its source word. Change number changes only the clicked word in its own phrase (issue #1673); it must not renumber the words in the other phrase.
#   - Filling the editor fields from a rule fires their change signals. _updating is set while that happens so the handlers don't mark an unchanged rule dirty.
#   - The test data page is read from its file and given to the view with setHtml(), like the rule tree. load()ing it as a file:// URL could leave it a black box until the window moved (#1672).
#   - Edits change the model in memory and call _markDirty() (adds "*" to the title) and _refreshRuleView() to redraw the tree. Nothing is written until a Save button or the close prompt.
#
#   CODE STRUCTURE
#
#   - WindowResult: what the caller gets back (saved, which rule to write or None for all, launch the Live Rule Tester).
#   - showMessageBox(): a QMessageBox that is made wide enough to show its whole title.
#   - RuleAssistantWindow:
#     - Setup, called from __init__: _aliasWidgets, _createWebViews, _populatePermutationsCombo, _connectSignals, _createContextMenus, _setupKeyboardShortcuts, _setupWebview, _loadData
#       (reads the rule file and the FLEx data file), _restoreWindowState.
#     - Showing a rule: _populateRuleList, _showRule, _refreshRuleView. _saveWindowState stores size, splitters and the last rule when the window closes.
#     - processItemClickedOn and the _enableDisable*MenuItems methods, which grey out menu items that don't apply to the clicked item (as in the Java version).
#     - Field and button handlers: _onRule*Changed, _onPermutationsChanged, _onOverwriteToggled, _onSave, _onSaveCreate, _onSaveCreateAll, _onTestInLrt, _onHelp, _onDisjointFeatures.
#     - Context-menu handlers, grouped by menu: _onWord*, _onCategory*, _onFeature*, _onAffix*, _onRule*. _chooseCategory/_chooseFeatureValue and the _*FeaturesFor* helpers build the choices.
#     - Helpers: _indexByIdentity, _wordOwningSelectedAffix, _findPhraseContainingWord, _findAndRemoveFeature, _findAndClearCategory.
#     - getResult, and closeEvent, which asks to save unsaved changes, saves window state, and emits finished.
#

from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebChannel import QWebChannel

import os
from typing import Optional, NamedTuple, cast
from pathlib import Path
from copy import deepcopy

from PyQt6.QtWidgets import (QMainWindow,  QListWidgetItem, QMenu, QMessageBox, QInputDialog, QDialog, QGridLayout, QSpacerItem, QSizePolicy)
from PyQt6.QtCore import Qt, QUrl, QPoint, pyqtSignal, QCoreApplication
from PyQt6.QtGui import QKeySequence, QShortcut, QAction, QIcon, QCloseEvent, QDesktopServices

import FTPaths
import Utils

_translate = QCoreApplication.translate

from RAutils import (
    FLExTransRuleGenerator, PhraseType, PermutationsValue, Word, Feature, Category, Affix, AffixType, Phrase, FLExData, XMLBackEndProvider, XMLFLExDataBackEndProvider,
    ConstituentFinder, ValidityChecker, WebPageProducer, WebPageInteractor, ApplicationPreferences,
    HeadValue, OverwriteRulesValue, FLExFeature, FLExFeatureValue, GREEK_VARIABLES,
)
from DisjointFeaturesEditorDlg import DisjointFeaturesEditorDialog
from ListChooserDialog import ListChooserDialog

# Generated from RuleAssistantWindow.ui by pyuic (do not hand-edit that file).
# Lives in Dev/Lib/Windows, which FlexTools puts on sys.path at runtime; the type checker can't see it.
from RuleAssistantWindow import Ui_RuleAssistantWindow # type: ignore

class WindowResult(NamedTuple):
    """Result returned from main window."""

    saved: bool
    ruleIndex: Optional[int]
    launchLrt: bool

def showMessageBox(parent, icon, title: str, text: str, buttons=QMessageBox.StandardButton.Ok, defaultButton=QMessageBox.StandardButton.NoButton):
    """Show a message box that is guaranteed wide enough to display its (sometimes long) window title.

    Qt sizes a message box to its message text, so a short message paired with a long window title leaves the title clipped in the
    title bar. We add a horizontal spacer to the box's grid layout, sized to the title text plus window-chrome padding, which forces
    a minimum width without shrinking a box that is already wider. Returns the StandardButton the user clicked.
    """

    box = QMessageBox(parent)
    box.setIcon(icon)
    box.setWindowTitle(title)
    box.setText(text)
    box.setStandardButtons(buttons)

    if defaultButton != QMessageBox.StandardButton.NoButton:

        box.setDefaultButton(defaultButton)

    # Pad past the title text to leave room for the window icon, the min/max/close buttons, and frame margins in the title bar.
    requiredWidth = box.fontMetrics().horizontalAdvance(title) + 180
    grid = box.layout()

    if isinstance(grid, QGridLayout):

        spacer = QSpacerItem(requiredWidth, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)
        grid.addItem(spacer, grid.rowCount(), 0, 1, grid.columnCount())

    box.exec()
    return box.standardButton(box.clickedButton())

class RuleAssistantWindow(QMainWindow):
    """Main window for the Rule Assistant application.

    Displays rules in a tree format, manages editing and generation.
    """

    # Signal emitted when window finishes (for FlexTools integration)
    finished = pyqtSignal()

    def __init__(self, ruleFile: str, flexDataFile: str, testDataFile: str, cameFromLrt: bool = False, uiLangCode: str = "en", parent=None):
        """Initialize the main window.

        Args:
            ruleFile: Path to rule XML file
            flexDataFile: Path to FLEx metadata XML file
            testDataFile: Path to test data HTML file
            cameFromLrt: Whether launched from Live Rule Tester
            uiLangCode: UI language code
            parent: Parent widget
        """
        super().__init__(parent)

        self.ruleFile = ruleFile
        self.flexDataFile = flexDataFile
        self.testDataFile = testDataFile

        # Recorded for the caller's benefit only. Every button, Test in LRT included, works the same whether or not we were started from the Live Rule Tester (issue #1449); it is
        # StartRuleAssistant that uses this to avoid launching a second tester on top of the one already waiting for us.
        self.cameFromLrt = cameFromLrt
        self.uiLangCode = uiLangCode

        # Data and state
        self._generator: Optional[FLExTransRuleGenerator] = None
        self._flexData: Optional[FLExData] = None
        self._currentRuleIndex = 0
        self._dirty = False
        # True while we programmatically populate editor widgets, so their change signals don't mark the rule dirty.
        self._updating = False
        self._result = WindowResult(saved=False, ruleIndex=None, launchLrt=False)

        # Services
        self._producer = WebPageProducer()
        self._finder = ConstituentFinder()
        self._preferences = ApplicationPreferences()

        # Selected constituents for context menu operations
        self._selectedWord: Optional[Word] = None
        self._selectedCategory: Optional[Category] = None
        self._selectedFeature: Optional[Feature] = None
        self._selectedAffix: Optional[Affix] = None

        # Setup UI from the compiled .ui form
        self.ui = Ui_RuleAssistantWindow()
        self.ui.setupUi(self)
        self.setWindowIcon(QIcon(os.path.join(FTPaths.TOOLS_DIR, 'FLExTransWindowIcon.ico')))
        self._aliasWidgets()
        self._createWebViews()
        self._populatePermutationsCombo()
        self._connectSignals()
        self._createContextMenus()
        self._setupKeyboardShortcuts()
        self._setupWebview()
        self._loadData()
        self._restoreWindowState()

        self.setWindowTitle(_translate("RuleAssistantWindow", "FLExTrans Rule Assistant"))

    def _aliasWidgets(self) -> None:
        """Expose the widgets created by the .ui under the names the rest of the
        controller uses."""

        # Alias each generated widget to a camelCase attribute used elsewhere in the controller.
        self.ruleList = self.ui.rule_list

        # Force a white foreground on the selected rule (over the highlight background) so the text stays readable instead of the dark
        # color the Win11 style leaves it. Matches the split feature grid in the Disjoint Features editor and the FLEx choosers.
        self.ruleList.setStyleSheet(
            "QListWidget { outline: 0; }"
            "QListWidget::item { border: 0; }"
            "QListWidget::item:selected {"
            " background-color: palette(highlight); color: white; }"
        )
        self.overwriteCheckbox = self.ui.overwrite_checkbox
        self.disjointButton = self.ui.disjoint_button
        self.ruleNameField = self.ui.rule_name_field
        self.ruleDescriptionField = self.ui.rule_description_field
        self.permutationsCombo = self.ui.permutations_combo
        self.testLrtButton = self.ui.test_lrt_button
        self.saveButton = self.ui.save_button
        self.saveCreateButton = self.ui.save_create_button
        self.saveAllButton = self.ui.save_all_button
        self.helpButton = self.ui.help_button

        # Spell out how the three Save buttons differ, since the labels alone don't make it obvious (issue #1450).
        self.saveButton.setToolTip(_translate("RuleAssistantWindow", "Save your rules in the Rule Assistant only. Nothing is written to the transfer rule file."))
        self.saveCreateButton.setToolTip(_translate("RuleAssistantWindow", "Save your rules and write the currently selected rule to the transfer rule file."))
        self.saveAllButton.setToolTip(_translate("RuleAssistantWindow", "Save your rules and write all of the rules to the transfer rule file."))

        # Splitter proportions (runtime tweak, not expressible in the .ui).
        self.ui.main_splitter.setSizes([200, 460])
        self.ui.v_splitter.setSizes([250, 750])
        self.ui.h_splitter.setSizes([400, 300])

        # Don't let a splitter handle drag a pane all the way shut. setChildrenCollapsible(False) keeps every pane visible so the widgets to the left of a handle can never be completely hidden.
        self.ui.main_splitter.setChildrenCollapsible(False)
        self.ui.v_splitter.setChildrenCollapsible(False)
        self.ui.h_splitter.setChildrenCollapsible(False)

    def _createWebViews(self) -> None:
        """Create the QWebEngineViews in code (kept out of the .ui to preserve the
        lazy initialization) and drop them into their placeholder layouts."""

        self.testDataView = QWebEngineView()
        self.ui.testDataLayout.addWidget(self.testDataView)
        self.treeView = QWebEngineView()
        self.ui.treeLayout.addWidget(self.treeView)

    def _populatePermutationsCombo(self) -> None:
        """Fill the permutations combo. A stable key is stored as item data so the
        displayed text can be translated without affecting the logic that reads it."""

        self.permutationsCombo.addItem(_translate("RuleAssistantWindow", "No"), "no")
        self.permutationsCombo.addItem(_translate("RuleAssistantWindow", "Including head-only rule"), "with head")
        self.permutationsCombo.addItem(_translate("RuleAssistantWindow", "Omitting head-only rule"), "not head")

    def _connectSignals(self) -> None:
        """Wire the .ui widgets to the controller's handlers."""

        self.ruleList.itemSelectionChanged.connect(self._onRuleSelected)
        self.ruleList.customContextMenuRequested.connect(self._onRuleListContextMenu)
        self.overwriteCheckbox.toggled.connect(self._onOverwriteToggled)
        self.disjointButton.clicked.connect(self._onDisjointFeatures)
        self.ruleNameField.textChanged.connect(self._onRuleNameChanged)
        self.ruleDescriptionField.textChanged.connect(self._onRuleDescriptionChanged)
        self.permutationsCombo.currentIndexChanged.connect(self._onPermutationsChanged)
        self.testLrtButton.clicked.connect(self._onTestInLrt)
        self.saveButton.clicked.connect(self._onSave)
        self.saveCreateButton.clicked.connect(self._onSaveCreate)
        self.saveAllButton.clicked.connect(self._onSaveCreateAll)
        self.helpButton.clicked.connect(self._onHelp)

    def _setupWebview(self) -> None:
        """Setup QWebEngineView with the QWebChannel bridge."""

        # Disable context menu on webview
        self.treeView.setContextMenuPolicy(Qt.ContextMenuPolicy.NoContextMenu)

        # Setup QWebChannel for full interactivity.
        self._channel = QWebChannel(self.treeView)
        self._interactor = WebPageInteractor(self)
        self._channel.registerObject("ftRuleGenApp", self._interactor)

        # page() is Optional; it is always present here, but guard to satisfy the type checker and be safe.
        treePage = self.treeView.page()

        if treePage is not None:

            treePage.setWebChannel(self._channel)

    @staticmethod
    def _addAction(menu: QMenu, text: str, slot) -> QAction:
        """Add a menu action and return it (typed; QMenu.addAction never returns None here)."""

        action = menu.addAction(text, slot)
        assert action is not None

        return action

    def _createContextMenus(self) -> None:
        """Create all context menus."""

        # Word context menu
        self._wordMenu = QMenu()
        self._wordMenu.addAction(_translate("RuleAssistantWindow", "Copy"), self._onWordDuplicate)
        self._wordMenu.addSeparator()
        self._wordMenu.addAction(_translate("RuleAssistantWindow", "Change number"), self._onWordChangeNumber)
        self._cmWordMarkAsHead = self._addAction(self._wordMenu, _translate("RuleAssistantWindow", "Mark as head"), self._onWordMarkAsHead)
        self._cmWordRemoveHead = self._addAction(self._wordMenu, _translate("RuleAssistantWindow", "Remove head marking"), self._onWordRemoveHead)
        self._wordMenu.addSeparator()
        self._wordMenu.addAction(_translate("RuleAssistantWindow", "Insert new before"), self._onWordInsertBefore)
        self._wordMenu.addAction(_translate("RuleAssistantWindow", "Insert new after"), self._onWordInsertAfter)
        self._wordMenu.addSeparator()
        self._cmWordInsertPrefix = self._addAction(self._wordMenu, _translate("RuleAssistantWindow", "Insert prefix"), self._onWordInsertPrefix)
        self._cmWordInsertSuffix = self._addAction(self._wordMenu, _translate("RuleAssistantWindow", "Insert suffix"), self._onWordInsertSuffix)
        self._cmWordInsertCategory = self._addAction(self._wordMenu, _translate("RuleAssistantWindow", "Insert category"), self._onWordInsertCategory)
        self._cmWordInsertFeature = self._addAction(self._wordMenu, _translate("RuleAssistantWindow", "Insert feature"), self._onWordInsertFeature)
        self._wordMenu.addSeparator()
        self._cmWordMoveLeft = self._addAction(self._wordMenu, _translate("RuleAssistantWindow", "Move left"), self._onWordMoveLeft)
        self._cmWordMoveRight = self._addAction(self._wordMenu, _translate("RuleAssistantWindow", "Move right"), self._onWordMoveRight)
        self._wordMenu.addSeparator()
        self._cmWordDelete = self._addAction(self._wordMenu, _translate("RuleAssistantWindow", "Delete"), self._onWordDelete)

        # Category context menu
        self._categoryMenu = QMenu()
        self._categoryMenu.addAction(_translate("RuleAssistantWindow", "Edit"), self._onCategoryEdit)
        self._categoryMenu.addSeparator()
        self._categoryMenu.addAction(_translate("RuleAssistantWindow", "Delete"), self._onCategoryDelete)

        # Feature context menu
        self._featureMenu = QMenu()
        self._featureMenu.addAction(_translate("RuleAssistantWindow", "Edit"), self._onFeatureEdit)
        self._featureMenu.addAction(_translate("RuleAssistantWindow", "Edit unmarked"), self._onFeatureEditUnmarked)
        self._cmFeatureEditRanking = self._addAction(self._featureMenu, _translate("RuleAssistantWindow", "Edit ranking"), self._onFeatureEditRanking)
        self._featureMenu.addSeparator()
        self._featureMenu.addAction(_translate("RuleAssistantWindow", "Delete"), self._onFeatureDelete)
        self._cmFeatureDeleteUnmarked = self._addAction(self._featureMenu, _translate("RuleAssistantWindow", "Delete unmarked"), self._onFeatureDeleteUnmarked)
        self._cmFeatureDeleteRanking = self._addAction(self._featureMenu, _translate("RuleAssistantWindow", "Delete ranking"), self._onFeatureDeleteRanking)

        # Affix context menu
        self._affixMenu = QMenu()
        self._affixMenu.addAction(_translate("RuleAssistantWindow", "Copy"), self._onAffixDuplicate)
        self._affixMenu.addSeparator()
        self._affixMenu.addAction(_translate("RuleAssistantWindow", "Toggle affix type"), self._onAffixToggleType)
        self._affixMenu.addSeparator()
        self._affixMenu.addAction(_translate("RuleAssistantWindow", "Insert new prefix before"), self._onAffixInsertPrefixBefore)
        self._affixMenu.addAction(_translate("RuleAssistantWindow", "Insert new prefix after"), self._onAffixInsertPrefixAfter)
        self._affixMenu.addAction(_translate("RuleAssistantWindow", "Insert new suffix before"), self._onAffixInsertSuffixBefore)
        self._affixMenu.addAction(_translate("RuleAssistantWindow", "Insert new suffix after"), self._onAffixInsertSuffixAfter)
        self._affixMenu.addSeparator()
        # Insert feature sits below the insert-new block, matching the position of "Insert feature" in the word context menu.
        self._cmAffixInsertFeature = self._addAction(self._affixMenu, _translate("RuleAssistantWindow", "Insert feature"), self._onAffixInsertFeature)
        self._affixMenu.addSeparator()
        self._cmAffixMoveLeft = self._addAction(self._affixMenu, _translate("RuleAssistantWindow", "Move left"), self._onAffixMoveLeft)
        self._cmAffixMoveRight = self._addAction(self._affixMenu, _translate("RuleAssistantWindow", "Move right"), self._onAffixMoveRight)
        self._affixMenu.addSeparator()
        self._affixMenu.addAction(_translate("RuleAssistantWindow", "Delete"), self._onAffixDelete)

        # Rule list context menu
        self._ruleMenu = QMenu()
        self._ruleMenu.addAction(_translate("RuleAssistantWindow", "Copy"), self._onRuleDuplicate)
        self._ruleMenu.addAction(_translate("RuleAssistantWindow", "Insert new before"), self._onRuleInsertBefore)
        self._ruleMenu.addAction(_translate("RuleAssistantWindow", "Insert new after"), self._onRuleInsertAfter)
        self._ruleMenu.addSeparator()
        self._cmRuleMoveUp = self._addAction(self._ruleMenu, _translate("RuleAssistantWindow", "Move up"), self._onRuleMoveUp)
        self._cmRuleMoveDown = self._addAction(self._ruleMenu, _translate("RuleAssistantWindow", "Move down"), self._onRuleMoveDown)
        self._ruleMenu.addSeparator()
        self._ruleMenu.addAction(_translate("RuleAssistantWindow", "Delete"), self._onRuleDelete)

    def _setupKeyboardShortcuts(self) -> None:
        """Setup keyboard shortcuts."""

        QShortcut(QKeySequence("Ctrl+S"), self, self._onSave)

    def _loadData(self) -> None:
        """Load rule and FLEx data files."""

        # Load rules
        self._generator = XMLBackEndProvider.loadDataFromFile(self.ruleFile)

        # Load FLEx data (optional)
        if self.flexDataFile:

            self._flexData = XMLFLExDataBackEndProvider.loadDataFromFile(self.flexDataFile)

        # Populate rule list
        self._populateRuleList()

        # Load the test data page. Give it to the view as HTML with the same qrc base URL the rule tree uses, rather than load()ing it as a file:// URL. Loaded as a file it could show as a
        # black box until the window was moved or resized (issue #1672), while the rule tree, given its HTML this way, always painted. The page is self-contained, so no file base is needed.
        if self.testDataFile and Path(self.testDataFile).exists():

            testDataHtml = Path(self.testDataFile).read_text(encoding='utf-8')
            self.testDataView.setHtml(testDataHtml, QUrl("qrc:///"))

        self._dirty = False

    def _populateRuleList(self, selectRow: int = 0) -> None:
        """Populate the rule list from the generator and select `selectRow`.

        Callers pass the row that should end up selected (e.g. the newly duplicated rule, or a
        rule that was just moved), because selecting a row here fires _onRuleSelected which sets
        _currentRuleIndex. Out-of-range values fall back to the first rule."""

        self.ruleList.clear()

        if self._generator:

            for i, rule in enumerate(self._generator.flexTransRules):

                item = QListWidgetItem(rule.name or f"Rule {i+1}")
                self.ruleList.addItem(item)

        # Select the requested rule (clamped to a valid row), which drives _currentRuleIndex via the selection handler.
        if self.ruleList.count() > 0:

            if selectRow < 0 or selectRow >= self.ruleList.count():

                selectRow = 0

            self.ruleList.setCurrentRow(selectRow)

    def _showRule(self, index: int) -> None:
        """Show a rule in the editor.

        Args:
            index: Rule index
        """

        if not self._generator or index < 0 or index >= len(self._generator.flexTransRules):

            return

        self._currentRuleIndex = index
        rule = self._generator.flexTransRules[index]

        # Populate the editor widgets from the model. Setting these fires their change signals, so guard with _updating to keep the handlers from writing back and marking the (unchanged) rule dirty.
        self._updating = True

        try:
            self.ruleNameField.setText(rule.name)
            self.ruleDescriptionField.setPlainText(rule.description)

            permKey = {
                PermutationsValue.no: "no",
                PermutationsValue.not_head: "not head",
                PermutationsValue.with_head: "with head",
            }.get(rule.createPermutations, "with head")
            permIndex = self.permutationsCombo.findData(permKey)
            self.permutationsCombo.setCurrentIndex(permIndex if permIndex >= 0 else 0)

            # Update overwrite checkbox
            self.overwriteCheckbox.setChecked(self._generator.overwriteRules.value == "yes")

        finally:
            self._updating = False

        # Generate and show HTML
        html = self._producer.produceWebPage(rule)
        self.treeView.setHtml(html, QUrl("qrc:///"))

    def _refreshRuleView(self) -> None:
        """Refresh the current rule display after editing."""

        if self._generator and 0 <= self._currentRuleIndex < len(self._generator.flexTransRules):

            rule = self._generator.flexTransRules[self._currentRuleIndex]

            # Update list item text
            item = self.ruleList.item(self._currentRuleIndex)

            if item:

                item.setText(rule.name or f"Rule {self._currentRuleIndex + 1}")

            # Re-render HTML
            html = self._producer.produceWebPage(rule)
            self.treeView.setHtml(html, QUrl("qrc:///"))

    def _restoreWindowState(self) -> None:
        """Restore window size and position from preferences."""

        # setupUi() has already applied the design-time size from the .ui, so the current width/height IS the .ui default; use it whenever no size has been saved yet (and to repair bad saved sizes).
        defaultWidth = self.width()
        defaultHeight = self.height()

        x = self._preferences.getWindowPositionX()
        y = self._preferences.getWindowPositionY()
        w = self._preferences.getWindowWidth(defaultWidth)
        h = self._preferences.getWindowHeight(defaultHeight)
        maximized = self._preferences.getWindowMaximized()

        # Ensure window is visible on screen (not above y=0)
        if y < 0:

            y = 50

        if x < 0:

            x = 50

        if w < 400:

            w = defaultWidth

        if h < 300:

            h = defaultHeight

        self.setGeometry(x, y, w, h)

        # Restore the three splitter positions if the user has saved them; otherwise keep the defaults set in _setupWidgets.
        mainSizes = self._preferences.getMainSplitterSizes()

        if mainSizes:

            self.ui.main_splitter.setSizes(mainSizes)

        vSizes = self._preferences.getVSplitterSizes()

        if vSizes:

            self.ui.v_splitter.setSizes(vSizes)

        hSizes = self._preferences.getHSplitterSizes()

        if hSizes:

            self.ui.h_splitter.setSizes(hSizes)

        if maximized:

            self.showMaximized()
        else:
            self.show()

        # Restore selected rule
        lastRule = self._preferences.getLastSelectedRule()

        if 0 <= lastRule < self.ruleList.count():

            self.ruleList.setCurrentRow(lastRule)

    def _saveWindowState(self) -> None:
        """Save window state to preferences."""

        self._preferences.setWindowPositionX(self.x())
        self._preferences.setWindowPositionY(self.y())
        self._preferences.setWindowWidth(self.width())
        self._preferences.setWindowHeight(self.height())
        self._preferences.setWindowMaximized(self.isMaximized())
        self._preferences.setLastSelectedRule(self._currentRuleIndex)
        self._preferences.setMainSplitterSizes(self.ui.main_splitter.sizes())
        self._preferences.setVSplitterSizes(self.ui.v_splitter.sizes())
        self._preferences.setHSplitterSizes(self.ui.h_splitter.sizes())
        self._preferences.sync()

    def processItemClickedOn(self, item: str, x: int, y: int) -> None:
        """Process a click on a tree element.

        Args:
            item: Element identifier (e.g., "w.5")
            x: Screen X coordinate
            y: Screen Y coordinate
        """

        if not self._generator:

            return

        rule = self._generator.flexTransRules[self._currentRuleIndex]
        typeCode = item[0]

        try:
            identifier = int(item[2:])

        except (ValueError, IndexError):

            return

        # Find the constituent
        constituent = self._finder.findConstituent(rule, identifier)

        if not constituent:

            return

        pos = QPoint(x, y)

        # Show appropriate context menu based on type
        # The typeCode tells us the concrete constituent subclass, so cast accordingly (the finder returns the base type).
        if typeCode == "w":

            self._selectedWord = cast(Word, constituent)
            self._enableDisableWordMenuItems(constituent)
            self._wordMenu.exec(pos)

        elif typeCode == "c":

            self._selectedCategory = cast(Category, constituent)
            self._categoryMenu.exec(pos)

        elif typeCode == "f":

            self._selectedFeature = cast(Feature, constituent)
            self._enableDisableFeatureMenuItems(constituent)
            self._featureMenu.exec(pos)

        elif typeCode == "a":

            self._selectedAffix = cast(Affix, constituent)
            self._enableDisableAffixMenuItems(constituent)
            self._affixMenu.exec(pos)

        elif typeCode == "p":

            # Phrase click does nothing
            pass

    # ------------------------------------------------------------------
    # Context-menu item enable/disable (mirrors the Java MainController so operations that don't apply to the clicked-on item are greyed out).
    # ------------------------------------------------------------------
    def _flexCategoryHasValidFeatures(self, word, phraseType) -> bool:
        """True if the word's (or corresponding source word's) category exists in
        the FLEx data for this phrase and that category has valid features."""

        if not self._flexData:

            return False

        cat = word.getCategoryOfWordOrCorrespondingSourceWord()

        if not cat or not cat.name:

            return False

        for flexCat in self._flexData.getFlexCategoriesForPhrase(phraseType):

            if flexCat.abbreviation == cat.name:

                return len(flexCat.validFeatures) > 0

        return False

    def _enableDisableWordMenuItems(self, word) -> None:

        phrase = word.parent

        if phrase is None:

            return

        phraseType = phrase.phraseType
        index = self._indexByIdentity(phrase.words, word)

        self._cmWordMoveLeft.setEnabled(index != 0)
        self._cmWordMoveRight.setEnabled(index != len(phrase.words) - 1)
        self._cmWordDelete.setEnabled(not (index == 0 and len(phrase.words) == 1))

        # Can only insert a category if the word doesn't already have one.
        cat = word.getCategoryOfWordOrCorrespondingSourceWord()
        self._cmWordInsertCategory.setEnabled(not (cat and cat.name))

        if phraseType == PhraseType.source:

            self._cmWordMarkAsHead.setEnabled(False)
            self._cmWordRemoveHead.setEnabled(False)

        elif word.head == HeadValue.yes:

            self._cmWordMarkAsHead.setEnabled(False)
            self._cmWordRemoveHead.setEnabled(True)
        else:
            self._cmWordMarkAsHead.setEnabled(True)
            self._cmWordRemoveHead.setEnabled(False)

        # Affixes can only be inserted on a word that has none yet.
        noAffixes = len(word.affixes) == 0
        self._cmWordInsertPrefix.setEnabled(noAffixes)
        self._cmWordInsertSuffix.setEnabled(noAffixes)

        self._cmWordInsertFeature.setEnabled(self._flexCategoryHasValidFeatures(word, phraseType))

    def _enableDisableAffixMenuItems(self, affix) -> None:

        word = affix.parent

        if word is None:

            return

        index = self._indexByIdentity(word.affixes, affix)
        self._cmAffixMoveLeft.setEnabled(index != 0)
        self._cmAffixMoveRight.setEnabled(index != len(word.affixes) - 1)

        phrase = word.parent
        phraseType = phrase.phraseType if phrase is not None else None
        self._cmAffixInsertFeature.setEnabled(self._flexCategoryHasValidFeatures(word, phraseType))

    def _enableDisableFeatureMenuItems(self, feature) -> None:

        # Find the word that owns this feature (directly, or via an affix).
        owner = feature.parent
        thisWord = None

        if isinstance(owner, Word):

            thisWord = owner

        elif isinstance(owner, Affix) and isinstance(owner.parent, Word):

            thisWord = owner.parent

        phrase = thisWord.parent if thisWord is not None else None

        if isinstance(phrase, Phrase) and phrase.phraseType == PhraseType.target and thisWord is not None:

            # Ranking only makes sense when the word has more than one feature (counting features on the word and on all its affixes).
            featureCount = len(thisWord.features) + sum(len(a.features) for a in thisWord.affixes)
            self._cmFeatureEditRanking.setEnabled(featureCount > 1)
        else:
            self._cmFeatureEditRanking.setEnabled(False)

        self._cmFeatureDeleteUnmarked.setEnabled(len(feature.unmarked) > 0)
        self._cmFeatureDeleteRanking.setEnabled(feature.ranking > 0)

    def _enableDisableRuleMenuItems(self) -> None:

        self._cmRuleMoveUp.setEnabled(self._currentRuleIndex != 0)
        last = len(self._generator.flexTransRules) - 1 if self._generator else 0
        self._cmRuleMoveDown.setEnabled(self._currentRuleIndex != last)

    def _markDirty(self) -> None:
        """Mark the document as changed."""

        if not self._dirty:

            self._dirty = True

            # Update title with asterisk
            currentTitle = self.windowTitle()

            if not currentTitle.endswith("*"):

                self.setWindowTitle(currentTitle + "*")

    # Signal handlers
    def _onRuleSelected(self) -> None:
        """Handle rule selection in list."""

        row = self.ruleList.currentRow()

        if row >= 0:

            self._showRule(row)

    def _onRuleNameChanged(self) -> None:
        """Handle rule name text change."""

        if self._updating:

            return

        if self._generator and 0 <= self._currentRuleIndex < len(self._generator.flexTransRules):

            self._generator.flexTransRules[self._currentRuleIndex].name = self.ruleNameField.text()

            # Update list
            item = self.ruleList.item(self._currentRuleIndex)

            if item:

                item.setText(self.ruleNameField.text())

            self._markDirty()

    def _onRuleDescriptionChanged(self) -> None:
        """Handle rule description text change."""

        if self._updating:

            return

        if self._generator and 0 <= self._currentRuleIndex < len(self._generator.flexTransRules):

            self._generator.flexTransRules[self._currentRuleIndex].description = (self.ruleDescriptionField.toPlainText())
            self._markDirty()

    def _onPermutationsChanged(self) -> None:
        """Handle permutations combo change."""

        if self._updating:

            return

        if self._generator and 0 <= self._currentRuleIndex < len(self._generator.flexTransRules):

            keyToEnum = {
                "no": PermutationsValue.no,
                "with head": PermutationsValue.with_head,
                "not head": PermutationsValue.not_head,
            }
            self._generator.flexTransRules[self._currentRuleIndex].createPermutations = (keyToEnum.get(self.permutationsCombo.currentData(), PermutationsValue.with_head))
            self._markDirty()

    def _onOverwriteToggled(self) -> None:
        """Handle overwrite checkbox toggle."""

        if self._updating:

            return

        if self._generator:

            self._generator.overwriteRules = (OverwriteRulesValue.yes if self.overwriteCheckbox.isChecked() else OverwriteRulesValue.no)
            self._markDirty()

    def _onSave(self) -> None:
        """Handle Save button."""

        if self._generator:

            XMLBackEndProvider.saveDataToFile(self._generator, self.ruleFile)
            self._dirty = False

            # Update title
            currentTitle = self.windowTitle()

            if currentTitle.endswith("*"):

                self.setWindowTitle(currentTitle[:-1])

    def _onSaveCreate(self) -> None:
        """Handle Save/Create button."""

        if not self._generator:

            return

        rule = self._generator.flexTransRules[self._currentRuleIndex]
        isValid, errorMsg = ValidityChecker.validateRule(rule)

        if not isValid:

            showMessageBox(self, QMessageBox.Icon.Critical, _translate("RuleAssistantWindow", "Problem with rule"), errorMsg)

            return

        self._onSave()
        self._result = WindowResult(saved=True, ruleIndex=self._currentRuleIndex, launchLrt=False)
        self.close()

    def _onSaveCreateAll(self) -> None:
        """Handle Save/Create All button."""

        if not self._generator:

            return

        for i, rule in enumerate(self._generator.flexTransRules):

            isValid, errorMsg = ValidityChecker.validateRule(rule)

            if not isValid:

                showMessageBox(self, QMessageBox.Icon.Critical, _translate("RuleAssistantWindow", "Problem with rule"), errorMsg)

                return

        self._onSave()
        self._result = WindowResult(saved=True, ruleIndex=None, launchLrt=False)
        self.close()

    def _onTestInLrt(self) -> None:
        """Handle Test In LRT button: ask which save option to use, then save and
        close, flagging that the Live Rule Tester should be launched afterward
        (mirrors the Java MainController.handleTestInLRT).

        The button stays enabled even when we were launched from the Live Rule Tester (issue #1449) so every button behaves the same no matter how the Rule Assistant was started. In that case
        closing already hands control back to the waiting Live Rule Tester, so the caller (RuleAssistantPy.StartRuleAssistant) drops the launch flag rather than starting a second, nested one."""

        if not self._generator:

            return

        box = QMessageBox(self)
        box.setIcon(QMessageBox.Icon.Question)
        box.setWindowTitle(_translate("RuleAssistantWindow", "Test in the Live Rule Tester"))
        box.setText(_translate("RuleAssistantWindow", "Choose which save option you want."))
        box.setInformativeText(_translate("RuleAssistantWindow", "Choose your option."))

        # Reuse the main window button labels so the wording (and the && for a literal ampersand) is defined only in the .ui.
        saveBtn = box.addButton(self.saveButton.text(), QMessageBox.ButtonRole.AcceptRole) # Currently "Save"
        saveCreateBtn = box.addButton(self.saveCreateButton.text(), QMessageBox.ButtonRole.AcceptRole) # Currently "Save & Write"
        saveCreateAllBtn = box.addButton(self.saveAllButton.text(), QMessageBox.ButtonRole.AcceptRole) # Currently "Save & Write All"
        box.addButton(_translate("RuleAssistantWindow", "Cancel"), QMessageBox.ButtonRole.RejectRole)

        box.exec()
        clicked = box.clickedButton()

        if clicked is saveCreateBtn:

            # Validate and create just the current rule, then launch LRT.
            rule = self._generator.flexTransRules[self._currentRuleIndex]
            isValid, errorMsg = ValidityChecker.validateRule(rule)

            if not isValid:

                showMessageBox(self, QMessageBox.Icon.Critical, _translate("RuleAssistantWindow", "Problem with rule"), errorMsg)

                return

            self._onSave()
            self._result = WindowResult(saved=True, ruleIndex=self._currentRuleIndex, launchLrt=True)
            self.close()

        elif clicked is saveCreateAllBtn:

            # Validate and create all rules, then launch LRT.
            for rule in self._generator.flexTransRules:

                isValid, errorMsg = ValidityChecker.validateRule(rule)

                if not isValid:

                    showMessageBox(self, QMessageBox.Icon.Critical, _translate("RuleAssistantWindow", "Problem with rule"), errorMsg)

                    return

            self._onSave()
            self._result = WindowResult(saved=True, ruleIndex=None, launchLrt=True)
            self.close()

        elif clicked is saveBtn:

            # Save the rule file only (no rule generation), then launch LRT.
            for rule in self._generator.flexTransRules:

                isValid, errorMsg = ValidityChecker.validateRule(rule)

                if not isValid:

                    showMessageBox(self, QMessageBox.Icon.Critical, _translate("RuleAssistantWindow", "Problem with rule"), errorMsg)

                    return

            self._onSave()
            self._result = WindowResult(saved=False, ruleIndex=None, launchLrt=True)
            self.close()

        # Cancel: do nothing.

    def _onHelp(self) -> None:
        """Open the FLExTrans user documentation at the Rule Assistant section."""

        helpFile = os.path.join(FTPaths.HELP_DIR, "UserDoc.htm")

        # Guard so a missing file doesn't crash the tool.
        if not os.path.exists(helpFile):

            showMessageBox(self, QMessageBox.Icon.Warning, _translate("RuleAssistantWindow", "Help"), _translate("RuleAssistantWindow", "Help file not found: {file}").format(file=Utils.shortenPathForDisplay(helpFile)))

            return

        # Jump to the Rule Assistant section. os.startfile can't carry a #fragment, so build a file URL with the anchor and let Qt open it in the default browser.
        url = QUrl.fromLocalFile(helpFile)
        url.setFragment("sRuleAssist")
        QDesktopServices.openUrl(url)

    def _onDisjointFeatures(self) -> None:
        """Handle Disjoint Features button."""

        if not self._generator or not self._flexData:

            showMessageBox(self, QMessageBox.Icon.Warning, _translate("RuleAssistantWindow", "Error"), _translate("RuleAssistantWindow", "No data loaded"))

            return

        dialog = DisjointFeaturesEditorDialog(self._generator, self._flexData, self)

        if dialog.exec() == QDialog.DialogCode.Accepted:

            self._markDirty()
            self._refreshRuleView()

    def _onRuleListContextMenu(self, pos: QPoint) -> None:
        """Handle rule list context menu."""

        item = self.ruleList.itemAt(pos)

        if item:

            self._enableDisableRuleMenuItems()
            self._ruleMenu.exec(self.ruleList.mapToGlobal(pos))

    # Word menu handlers
    def _onWordDuplicate(self) -> None:
        """Duplicate selected word."""

        if not self._selectedWord or not self._generator:

            return

        phrase = self._findPhraseContainingWord(self._generator.flexTransRules[self._currentRuleIndex], self._selectedWord)

        if not phrase:

            return

        index = self._indexByIdentity(phrase.words, self._selectedWord)
        newWord = deepcopy(self._selectedWord)
        phrase.words.insert(index + 1, newWord)
        self._markDirty()
        self._refreshRuleView()

    def _onWordChangeNumber(self) -> None:
        """Change selected word's number."""

        if not self._selectedWord or not self._generator:

            return

        phrase = self._findPhraseContainingWord(self._generator.flexTransRules[self._currentRuleIndex], self._selectedWord)

        if not phrase:

            return

        newId, ok = QInputDialog.getText(self, _translate("RuleAssistantWindow", "Word Number"), _translate("RuleAssistantWindow", "Choose word number:"), text=self._selectedWord.wordId)

        if ok and newId:

            # Change only the clicked word, within its own phrase (issue #1673). Renumbering every word that shared the old number, in both the source and the target, turned all of them
            # into the new number at once. If another word in the same phrase already has the new number, changeIdOfWord gives it the old one, so the phrase keeps distinct numbers (as Java does).
            index = self._indexByIdentity(phrase.words, self._selectedWord)
            phrase.changeIdOfWord(index, self._selectedWord.wordId, newId)
            self._markDirty()
            self._refreshRuleView()

    def _onWordMarkAsHead(self) -> None:
        """Mark selected word as head."""

        if not self._selectedWord or not self._generator:

            return

        phrase = self._findPhraseContainingWord(self._generator.flexTransRules[self._currentRuleIndex], self._selectedWord)

        if phrase:

            phrase.markWordAsHead(self._selectedWord)
            self._markDirty()
            self._refreshRuleView()

    def _onWordRemoveHead(self) -> None:
        """Remove head marking from selected word."""

        if not self._selectedWord:

            return

        self._selectedWord.head = HeadValue.no
        self._markDirty()
        self._refreshRuleView()

    def _onWordInsertBefore(self) -> None:
        """Insert word before selected word."""

        if not self._selectedWord or not self._generator:

            return

        phrase = self._findPhraseContainingWord(self._generator.flexTransRules[self._currentRuleIndex], self._selectedWord)

        if not phrase:

            return

        index = self._indexByIdentity(phrase.words, self._selectedWord)
        phrase.insertNewWordAt(index)
        self._markDirty()
        self._refreshRuleView()

    def _onWordInsertAfter(self) -> None:
        """Insert word after selected word."""

        if not self._selectedWord or not self._generator:

            return

        phrase = self._findPhraseContainingWord(self._generator.flexTransRules[self._currentRuleIndex], self._selectedWord)

        if not phrase:

            return

        index = self._indexByIdentity(phrase.words, self._selectedWord)
        phrase.insertNewWordAt(index + 1)
        self._markDirty()
        self._refreshRuleView()

    def _onWordInsertPrefix(self) -> None:
        """Insert prefix on selected word."""

        if not self._selectedWord:

            return

        newAffix = Affix(affixType=AffixType.prefix)
        self._selectedWord.affixes.append(newAffix)
        self._markDirty()
        self._refreshRuleView()

    def _onWordInsertSuffix(self) -> None:
        """Insert suffix on selected word."""

        if not self._selectedWord:

            return

        newAffix = Affix(affixType=AffixType.suffix)
        self._selectedWord.affixes.append(newAffix)
        self._markDirty()
        self._refreshRuleView()

    def _chooseCategory(self, categories, currentCategory):
        """Ask the user to pick a category from a list. Returns the chosen
        FLExCategory or None if cancelled."""

        items = [(c.abbreviation, c) for c in categories]
        currentIndex = 0

        if currentCategory is not None:

            for i, c in enumerate(categories):

                if c.abbreviation == currentCategory.name:

                    currentIndex = i

                    break

        return ListChooserDialog.choose(self, _translate("RuleAssistantWindow", "FLEx Category Chooser"), items, currentIndex)

    def _fullFlexFeaturesForWord(self, word):
        """Return the complete FLEx features valid for the word's category, each with all its values. This is the raw list, without the single-value "in use" quick-picks or disjoint-set synthetics that _flexFeaturesForWord prepends for the feature chooser. Use this when you need a feature's real values (e.g. the unmarked-value editor)."""

        if not self._flexData or word is None:

            return []

        phrase = word.parent

        if phrase is None:

            return []

        cat = word.getCategoryOfWordOrCorrespondingSourceWord()
        catAbbr = cat.name if cat else ""
        return self._flexData.getFeaturesInPhraseForCategory(phrase.phraseType, catAbbr)

    def _flexFeaturesForWord(self, word):
        """FLEx features to offer for a word, filtered to the word's category and
        phrase. Mirrors the Java MainController.processInsertFeature, which shows
        only the features valid for the word's category: features already in use
        first, then any applicable disjoint feature sets, then the rest of the
        category's features (rather than every feature in the project)."""

        if not self._flexData or word is None:

            return []

        phrase = word.parent

        if phrase is None:

            return []

        phraseType = phrase.phraseType
        featuresForCategory = self._fullFlexFeaturesForWord(word)
        featuresInUse = phrase.getFeaturesInUseForCategory(featuresForCategory)
        disjointFeatures = self._disjointFeaturesFor(featuresForCategory, phraseType)

        # Order matches Java (MainController.processInsertFeature): the single-value "in use" features first (a quick-pick of values already used in the phrase, e.g. gender:α), then the disjoint-set features, then the full list of the category's features.
        # No dedup here: the in-use entries are deliberately the same values that also appear in the full list below; surfacing them at the top is exactly the "easy access" behavior we want.
        return list(featuresInUse) + disjointFeatures + list(featuresForCategory)

    def _disjointFeaturesFor(self, featuresForCategory, phraseType):
        """Build a synthetic FLEx feature for each disjoint feature set whose
        sub-features are all present in this category. Mirrors the Java
        MainController.addAnyDisjointFeatures: each qualifying set becomes one
        feature named after the set, with the Greek variable values."""

        if not self._generator or not self._flexData:

            return []

        # Number of variable values comes from the phrase's FLEx data.
        if phraseType == PhraseType.source:

            maxVars = self._flexData.sourceData.maxVariables
        else:
            maxVars = self._flexData.targetData.maxVariables

        result = []

        for dfSet in self._generator.disjointFeatures:

            if dfSet.hasFlexFeatureInList(featuresForCategory):

                ff = FLExFeature(name=dfSet.name)

                for i in range(min(maxVars, len(GREEK_VARIABLES))):

                    ff.values.append(FLExFeatureValue(abbreviation=GREEK_VARIABLES[i], feature=ff))

                result.append(ff)

        return result

    def _chooseFeatureValue(self, features, currentFeature=None):
        """Ask the user to pick a feature:value pair from a list. Returns
        (FLExFeature, FLExFeatureValue) or None if cancelled."""

        items = []
        currentIndex = 0
        curLabel = currentFeature.label if currentFeature else None
        curValue = currentFeature.getMatchOrValue() if currentFeature else None

        for feature in features:

            for value in feature.values:

                if curLabel and feature.name == curLabel and value.abbreviation == curValue:

                    currentIndex = len(items)

                # Display a space after the colon (e.g. "gender: pl") for readability; the data tuple keeps the unspaced abbreviation, so what is written to the XML is unaffected.
                items.append((f"{feature.name}: {value.abbreviation}", (feature, value)))

        return ListChooserDialog.choose(self, _translate("RuleAssistantWindow", "FLEx Feature Value Chooser"), items, currentIndex)

    def _onWordInsertCategory(self) -> None:
        """Insert category on selected word."""

        if not self._selectedWord or not self._flexData:

            return

        # Get all available categories
        allCategories = []

        if self._flexData.sourceData:

            allCategories.extend(self._flexData.sourceData.categories)

        if self._flexData.targetData:

            allCategories.extend(self._flexData.targetData.categories)

        # Remove duplicates and sort
        seen = set()
        uniqueCategories = []

        for cat in allCategories:

            if cat.abbreviation not in seen:

                uniqueCategories.append(cat)
                seen.add(cat.abbreviation)

        if not uniqueCategories:

            showMessageBox(self, QMessageBox.Icon.Warning, _translate("RuleAssistantWindow", "Error"), _translate("RuleAssistantWindow", "No categories available"))

            return

        # Get current category for pre-selection
        currentCategory = Category(name=self._selectedWord.wordCategory) if self._selectedWord.wordCategory else None

        chosen = self._chooseCategory(uniqueCategories, currentCategory)

        if chosen:

            self._selectedWord.wordCategory = chosen.abbreviation
            self._selectedWord.categoryConstituent = Category(name=chosen.abbreviation)
            self._markDirty()
            self._refreshRuleView()

    def _onWordInsertFeature(self) -> None:
        """Insert feature on selected word."""

        if not self._selectedWord or not self._flexData:

            return

        # Only offer features valid for the word's category (matches Java).
        allFeatures = self._flexFeaturesForWord(self._selectedWord)

        if not allFeatures:

            showMessageBox(self, QMessageBox.Icon.Warning, _translate("RuleAssistantWindow", "Error"), _translate("RuleAssistantWindow", "No features available"))

            return

        result = self._chooseFeatureValue(allFeatures)

        if result:

            flexFeature, flexValue = result

            newFeature = Feature(label=flexFeature.name)

            # Assign the chosen abbreviation to the correct attribute based on whether it's a Greek variable or a concrete value.
            self._assignFeatureMatchOrValue(newFeature, flexValue.abbreviation)

            self._selectedWord.features.append(newFeature)
            self._markDirty()
            self._refreshRuleView()

    def _onWordMoveLeft(self) -> None:
        """Move selected word left."""

        if not self._selectedWord or not self._generator:

            return

        phrase = self._findPhraseContainingWord(self._generator.flexTransRules[self._currentRuleIndex], self._selectedWord)

        if not phrase:

            return

        index = self._indexByIdentity(phrase.words, self._selectedWord)

        if index > 0:

            phrase.swapPositionOfWords(index, index - 1)
            self._markDirty()
            self._refreshRuleView()

    def _onWordMoveRight(self) -> None:
        """Move selected word right."""

        if not self._selectedWord or not self._generator:

            return

        phrase = self._findPhraseContainingWord(self._generator.flexTransRules[self._currentRuleIndex], self._selectedWord)

        if not phrase:

            return

        index = self._indexByIdentity(phrase.words, self._selectedWord)

        if index < len(phrase.words) - 1:

            phrase.swapPositionOfWords(index, index + 1)
            self._markDirty()
            self._refreshRuleView()

    def _onWordDelete(self) -> None:
        """Delete selected word."""

        if not self._selectedWord or not self._generator:

            return

        phrase = self._findPhraseContainingWord(self._generator.flexTransRules[self._currentRuleIndex], self._selectedWord)

        if phrase:

            index = self._indexByIdentity(phrase.words, self._selectedWord)
            phrase.words.pop(index)
            self._markDirty()
            self._refreshRuleView()

    # Category menu handlers
    def _onCategoryEdit(self) -> None:
        """Edit selected category."""

        if not self._selectedCategory or not self._flexData:

            return

        # Get all available categories
        allCategories = []

        if self._flexData.sourceData:

            allCategories.extend(self._flexData.sourceData.categories)

        if self._flexData.targetData:

            allCategories.extend(self._flexData.targetData.categories)

        # Remove duplicates
        seen = set()
        uniqueCategories = []

        for cat in allCategories:

            if cat.abbreviation not in seen:

                uniqueCategories.append(cat)
                seen.add(cat.abbreviation)

        if not uniqueCategories:

            return

        currentCategory = Category(name=self._selectedCategory.name) if self._selectedCategory.name else None

        chosen = self._chooseCategory(uniqueCategories, currentCategory)

        if chosen:

            self._selectedCategory.name = chosen.abbreviation

            # Also update the owning word's wordCategory: the XML is serialized from word.wordCategory, not from the category constituent's name, so without this the saved file keeps the old category. (Mirrors _onWordInsertCategory, which sets both.)
            owner = self._selectedCategory.parent

            if isinstance(owner, Word):

                owner.wordCategory = chosen.abbreviation

            self._markDirty()
            self._refreshRuleView()

    def _onCategoryDelete(self) -> None:
        """Delete selected category."""

        if not self._selectedCategory or not self._generator:

            return

        rule = self._generator.flexTransRules[self._currentRuleIndex]

        # Find parent word and clear its category
        self._findAndClearCategory(rule, self._selectedCategory)
        self._markDirty()
        self._refreshRuleView()

    # Feature menu handlers
    @staticmethod
    def _assignFeatureMatchOrValue(feature, abbreviation: str) -> None:
        """Assign a chosen feature abbreviation to the correct attribute (matches Java).

        Greek agreement variables go on the match attribute (with value cleared); concrete feature values go on the value attribute (with match cleared)."""

        # Strip any surrounding spaces so the value stored (and later written to the XML) never picks up display spacing.
        abbreviation = abbreviation.strip()

        if FLExFeatureValue.isGreek(abbreviation):

            feature.match = abbreviation
            feature.value = ""
        else:
            feature.value = abbreviation
            feature.match = ""

    def _onFeatureEdit(self) -> None:
        """Edit selected feature."""

        if not self._selectedFeature or not self._flexData:

            return

        # Filter by the owning word's category (matches Java). The feature's owner is either the word directly or an affix on the word.
        owner = self._selectedFeature.parent

        if isinstance(owner, Word):

            ownerWord = owner

        elif isinstance(owner, Affix):

            ownerWord = owner.parent
        else:
            ownerWord = None

        allFeatures = self._flexFeaturesForWord(ownerWord)

        if not allFeatures:

            return

        # Pre-select current feature for dialog
        currentFeature = Feature(
            label=self._selectedFeature.label,
            value=self._selectedFeature.value
        ) if self._selectedFeature.label else None

        result = self._chooseFeatureValue(allFeatures, currentFeature)

        if result:

            flexFeature, flexValue = result
            self._selectedFeature.label = flexFeature.name

            # Assign the chosen abbreviation to the correct attribute based on whether it's a Greek variable or a concrete value.
            self._assignFeatureMatchOrValue(self._selectedFeature, flexValue.abbreviation)

            self._markDirty()
            self._refreshRuleView()

    def _onFeatureEditUnmarked(self) -> None:
        """Set the unmarked value of the selected feature by picking from the feature's FLEx values (matches Java).

        The Java version shows a list of the feature's possible values, not a free-text box, so the user can only choose
        a real value for the feature. (Clearing the unmarked value is handled separately by 'Delete unmarked'.)"""

        if not self._selectedFeature or not self._flexData:

            return

        # The feature's owner is either the word directly or an affix on the word; we filter FLEx values by that word.
        owner = self._selectedFeature.parent

        if isinstance(owner, Word):

            ownerWord = owner

        elif isinstance(owner, Affix):

            ownerWord = owner.parent
        else:
            ownerWord = None

        # Find the FLEx feature whose name matches this feature's label, so we can offer its values. Use the full feature list (not the chooser list, whose single-value "in use" entries would shadow the full feature and leave only the Greek value to offer).
        flexFeature = None

        for f in self._fullFlexFeaturesForWord(ownerWord):

            if f.name == self._selectedFeature.label:

                flexFeature = f
                break

        if not flexFeature or not flexFeature.values:

            showMessageBox(self, QMessageBox.Icon.Warning, _translate("RuleAssistantWindow", "Edit unmarked"), _translate("RuleAssistantWindow", "No values available for this feature."))

            return

        # Build the value list, pre-selecting the current unmarked value if it is among them. Skip the Greek agreement variables (added to every feature for matching); an unmarked default must be a real value.
        items = []
        currentIndex = 0

        for value in flexFeature.values:

            if FLExFeatureValue.isGreek(value.abbreviation):

                continue

            if value.abbreviation == self._selectedFeature.unmarked:

                currentIndex = len(items)

            items.append((value.abbreviation, value.abbreviation))

        # Everything may have been a Greek variable, leaving no real value to choose.
        if not items:

            showMessageBox(self, QMessageBox.Icon.Warning, _translate("RuleAssistantWindow", "Edit unmarked"), _translate("RuleAssistantWindow", "No feature values found."))

            return

        chosen = ListChooserDialog.choose(self, _translate("RuleAssistantWindow", "Unmarked Value Chooser"), items, currentIndex)

        if chosen is not None:

            self._selectedFeature.unmarked = chosen
            self._markDirty()
            self._refreshRuleView()

    def _onFeatureEditRanking(self) -> None:
        """Edit ranking of selected feature."""

        if not self._selectedFeature:

            return

        value, ok = QInputDialog.getInt(self, _translate("RuleAssistantWindow", "Ranking for Feature"), _translate("RuleAssistantWindow", "Choose ranking:"), self._selectedFeature.ranking, 0, 9999, 1)

        if ok:

            self._selectedFeature.ranking = value
            self._markDirty()
            self._refreshRuleView()

    def _onFeatureDelete(self) -> None:
        """Delete selected feature."""

        if not self._selectedFeature or not self._generator:

            return

        rule = self._generator.flexTransRules[self._currentRuleIndex]

        # Find parent word or affix and remove feature
        self._findAndRemoveFeature(rule, self._selectedFeature)
        self._markDirty()
        self._refreshRuleView()

    def _onFeatureDeleteUnmarked(self) -> None:
        """Delete unmarked value from selected feature."""

        if not self._selectedFeature:

            return

        self._selectedFeature.unmarked = ""
        self._markDirty()
        self._refreshRuleView()

    def _onFeatureDeleteRanking(self) -> None:
        """Delete ranking from selected feature."""

        if not self._selectedFeature:

            return

        self._selectedFeature.ranking = 0
        self._markDirty()
        self._refreshRuleView()

    # Affix menu handlers
    def _onAffixDuplicate(self) -> None:
        """Duplicate selected affix."""

        word = self._wordOwningSelectedAffix()

        if not self._selectedAffix or not word:

            return

        index = self._indexByIdentity(word.affixes, self._selectedAffix)
        newAffix = deepcopy(self._selectedAffix)
        word.affixes.insert(index + 1, newAffix)
        self._markDirty()
        self._refreshRuleView()

    def _onAffixToggleType(self) -> None:
        """Toggle affix type (prefix <-> suffix)."""

        if not self._selectedAffix:

            return

        self._selectedAffix.affixType = (AffixType.suffix if self._selectedAffix.affixType == AffixType.prefix else AffixType.prefix)
        self._markDirty()
        self._refreshRuleView()

    def _onAffixInsertFeature(self) -> None:
        """Insert feature on selected affix."""

        if not self._selectedAffix or not self._flexData:

            return

        # Filter by the owning word's category (matches Java, which derives the word from the affix's parent).
        allFeatures = self._flexFeaturesForWord(self._selectedAffix.parent)

        if not allFeatures:

            showMessageBox(self, QMessageBox.Icon.Warning, _translate("RuleAssistantWindow", "Error"), _translate("RuleAssistantWindow", "No features available"))

            return

        result = self._chooseFeatureValue(allFeatures)

        if result:

            flexFeature, flexValue = result

            newFeature = Feature(label=flexFeature.name)

            # Assign the chosen abbreviation to the correct attribute based on whether it's a Greek variable or a concrete value.
            self._assignFeatureMatchOrValue(newFeature, flexValue.abbreviation)
            
            self._selectedAffix.features.append(newFeature)
            self._markDirty()
            self._refreshRuleView()

    def _onAffixInsertPrefixBefore(self) -> None:
        """Insert prefix before selected affix."""

        word = self._wordOwningSelectedAffix()

        if not self._selectedAffix or not word:

            return

        index = self._indexByIdentity(word.affixes, self._selectedAffix)
        newAffix = Affix(affixType=AffixType.prefix)
        word.affixes.insert(index, newAffix)
        self._markDirty()
        self._refreshRuleView()

    def _onAffixInsertPrefixAfter(self) -> None:
        """Insert prefix after selected affix."""

        word = self._wordOwningSelectedAffix()

        if not self._selectedAffix or not word:

            return

        index = self._indexByIdentity(word.affixes, self._selectedAffix)
        newAffix = Affix(affixType=AffixType.prefix)
        word.affixes.insert(index + 1, newAffix)
        self._markDirty()
        self._refreshRuleView()

    def _onAffixInsertSuffixBefore(self) -> None:
        """Insert suffix before selected affix."""

        word = self._wordOwningSelectedAffix()

        if not self._selectedAffix or not word:

            return

        index = self._indexByIdentity(word.affixes, self._selectedAffix)
        newAffix = Affix(affixType=AffixType.suffix)
        word.affixes.insert(index, newAffix)
        self._markDirty()
        self._refreshRuleView()

    def _onAffixInsertSuffixAfter(self) -> None:
        """Insert suffix after selected affix."""

        word = self._wordOwningSelectedAffix()

        if not self._selectedAffix or not word:

            return

        index = self._indexByIdentity(word.affixes, self._selectedAffix)
        newAffix = Affix(affixType=AffixType.suffix)
        word.affixes.insert(index + 1, newAffix)
        self._markDirty()
        self._refreshRuleView()

    def _onAffixMoveLeft(self) -> None:
        """Move selected affix left."""

        word = self._wordOwningSelectedAffix()

        if not self._selectedAffix or not word:

            return

        index = self._indexByIdentity(word.affixes, self._selectedAffix)

        if index > 0:

            word.affixes[index], word.affixes[index - 1] = word.affixes[index - 1], word.affixes[index]
            self._markDirty()
            self._refreshRuleView()

    def _onAffixMoveRight(self) -> None:
        """Move selected affix right."""

        word = self._wordOwningSelectedAffix()

        if not self._selectedAffix or not word:

            return

        index = self._indexByIdentity(word.affixes, self._selectedAffix)

        if index < len(word.affixes) - 1:

            word.affixes[index], word.affixes[index + 1] = word.affixes[index + 1], word.affixes[index]
            self._markDirty()
            self._refreshRuleView()

    def _onAffixDelete(self) -> None:
        """Delete selected affix."""

        word = self._wordOwningSelectedAffix()

        if not self._selectedAffix or not word:

            return

        index = self._indexByIdentity(word.affixes, self._selectedAffix)
        word.affixes.pop(index)
        self._markDirty()
        self._refreshRuleView()

    # Rule menu handlers
    def _onRuleDuplicate(self) -> None:
        """Copy the selected rule, giving the new rule a unique 'X - Copy' style name."""

        if self._generator:

            # Collect the existing rule names before duplicating so we can find a name that doesn't collide.
            existingNames = [rule.name for rule in self._generator.flexTransRules]

            # duplicateRule inserts the new rule at this index, so that's the row to select afterwards.
            newIndex = self._currentRuleIndex
            newRule = self._generator.duplicateRule(self._currentRuleIndex)

            if newRule:

                # Apply the shared 'Copy' naming algorithm (the same one used when inserting a target text into FLEx) so the copy gets a unique name.
                newRule.name = Utils.makeUniqueName(newRule.name, existingNames)

            # Select the newly duplicated rule so the user can edit it immediately (issue #1447).
            self._populateRuleList(newIndex)
            self._markDirty()

    def _onRuleInsertBefore(self) -> None:
        """Insert new rule before selected."""

        if not self._generator:

            return

        self._insertNewRuleAt(self._currentRuleIndex)

    def _onRuleInsertAfter(self) -> None:
        """Insert new rule after selected."""

        if not self._generator:

            return

        self._insertNewRuleAt(self._currentRuleIndex + 1)

    def _insertNewRuleAt(self, index: int) -> None:
        """Insert a new, editable rule (with word boxes) at the given index and
        select it so it is shown in the editor."""

        if not self._generator:

            return

        self._generator.insertNewRule(index, f"Rule {len(self._generator.flexTransRules) + 1}")
        self._populateRuleList(index)
        self._markDirty()

    def _onRuleMoveUp(self) -> None:
        """Move selected rule up."""

        if not self._generator or self._currentRuleIndex <= 0:

            return

        rules = self._generator.flexTransRules
        rules[self._currentRuleIndex], rules[self._currentRuleIndex - 1] = rules[self._currentRuleIndex - 1], rules[self._currentRuleIndex]
        # Keep the moved rule selected rather than jumping back to the first rule (issue #1447).
        self._populateRuleList(self._currentRuleIndex - 1)
        self._markDirty()

    def _onRuleMoveDown(self) -> None:
        """Move selected rule down."""

        if not self._generator or self._currentRuleIndex >= len(self._generator.flexTransRules) - 1:

            return

        rules = self._generator.flexTransRules
        rules[self._currentRuleIndex], rules[self._currentRuleIndex + 1] = rules[self._currentRuleIndex + 1], rules[self._currentRuleIndex]
        # Keep the moved rule selected rather than jumping back to the first rule (issue #1447).
        self._populateRuleList(self._currentRuleIndex + 1)
        self._markDirty()

    def _onRuleDelete(self) -> None:
        """Delete selected rule."""

        if not self._generator or self._currentRuleIndex < 0:

            return

        if len(self._generator.flexTransRules) == 1:

            showMessageBox(self, QMessageBox.Icon.Warning, _translate("RuleAssistantWindow", "Error"), _translate("RuleAssistantWindow", "Cannot delete the last rule"))

            return

        self._generator.flexTransRules.pop(self._currentRuleIndex)

        # After removing a rule, keep the selection on the rule that shifted into its place, or the new last rule if we removed the last one.
        newIndex = self._currentRuleIndex

        if newIndex >= len(self._generator.flexTransRules):

            newIndex = len(self._generator.flexTransRules) - 1

        self._populateRuleList(newIndex)
        self._markDirty()

    # Helper methods
    def _indexByIdentity(self, items, target) -> int:
        """Return the position of target within items, matched by object identity.

        The rule constituents (Word, Affix, Feature, ...) are @dataclasses, so their
        auto-generated __eq__ compares by field values. list.index()/in/remove therefore match
        the first *value-equal* item, which is the wrong one when value-equal duplicates coexist
        (e.g. a duplicated affix, or two blank words/affixes). The selected constituent is always
        the exact instance the user clicked, so identity is the correct comparison. Returns -1 if
        not found, though the selected object should always be present.
        """

        for index, item in enumerate(items):

            if item is target:

                return index

        return -1

    def _wordOwningSelectedAffix(self) -> Optional[Word]:
        """Return the word that owns the selected (clicked) affix, or None.

        The affix handlers must work on this word, not on _selectedWord. _selectedWord is only set when a word box is clicked, so after an affix click it still holds whatever word
        was clicked last, which may be a different word entirely (issue #1657). The affix's parent is reliable because produceWebPage resets every parent link on each redraw.
        """

        if not self._selectedAffix:

            return None

        word = self._selectedAffix.parent

        return word if isinstance(word, Word) else None

    def _findPhraseContainingWord(self, rule, word) -> Optional["Phrase"]:
        """Find which phrase contains the given word.

        Args:
            rule: The current FLExTransRule
            word: The Word to find

        Returns:
            The Phrase containing the word, or None
        """

        # Identity, not value-equality: a source word and a target word can be value-equal (e.g. same wordId and content), so "in" could report the wrong phrase.
        if self._indexByIdentity(rule.source.words, word) != -1:

            return rule.source

        if self._indexByIdentity(rule.target.words, word) != -1:

            return rule.target

        return None

    def _findAndRemoveFeature(self, rule, feature) -> None:
        """Find and remove a feature from a word or affix.

        Args:
            rule: The current FLExTransRule
            feature: The Feature to remove
        """

        # Match by object identity, not value equality. Feature is a @dataclass, so its auto-generated __eq__ compares field values; two boxes can hold value-equal features (e.g. the same BantuNounGender:β on both a word and its prefix). Using "in"/remove would then delete the first value-equal match found (the word's), not the one the user clicked.
        for word in rule.source.words + rule.target.words:

            for index, wordFeature in enumerate(word.features):

                if wordFeature is feature:

                    del word.features[index]

                    return

            for affix in word.affixes:

                for index, affixFeature in enumerate(affix.features):

                    if affixFeature is feature:

                        del affix.features[index]

                        return

    def _findAndClearCategory(self, rule, category) -> None:
        """Find and clear a category from its parent word.

        Args:
            rule: The current FLExTransRule
            category: The Category to clear
        """

        for word in rule.source.words + rule.target.words:

            # Compare by name since category objects may not be the same instance
            if word.categoryConstituent and word.categoryConstituent.name == category.name:

                word.wordCategory = ""
                word.categoryConstituent = Category(name="")

                return

    def getResult(self) -> WindowResult:
        """Get the result from the window.

        Returns:
            WindowResult tuple with (saved, ruleIndex, launchLrt)
        """

        return self._result

    def closeEvent(self, a0: Optional[QCloseEvent]) -> None:
        """Handle window close event. The parameter name/type match QWidget.closeEvent."""

        if self._dirty:

            reply = showMessageBox(
                self, QMessageBox.Icon.Question,
                _translate("RuleAssistantWindow", "Changes may have been made."),
                _translate("RuleAssistantWindow", "Do you want to save any changes?"),
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )

            if reply == QMessageBox.StandardButton.Yes:

                self._onSave()

        self._saveWindowState()

        if a0 is not None:

            a0.accept()

        self.finished.emit()
