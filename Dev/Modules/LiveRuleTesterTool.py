#
#   LiveRuleTesterTool
#
#   Ron Lockwood
#   SIL International
#   7/2/16
#
#   Version 3.17.15 - 12/4/26 - Ron Lockwood
#    Start on a test sent from the Testbed Log Viewer or Testbed Editor, showing its words in a Temporary Text, a mode with the buttons that close the window turned off.
#
#   Version 3.17.14 - 10/12/26 - Ron Lockwood
#    Fixes #1626. Ask the user to confirm adding a test when a transfer has been done since the last synthesis, since the expected result would then be stale. Also clear the results and disable
#    Add to Testbed whenever the selected sentence, words or manual entry change.
#
#   Version 3.17.13 - 10/7/26 - Ron Lockwood
#    Tag the testbed file's backup copy as made before a test was added.
#
#   Version 3.17.12 - 9/30/26 - Ron Lockwood
#    Rebuild Bilingual Lexicon and changing the source text reopen the project in place (same FLExProject object) instead of creating a new one, so no one is left holding a closed project.
#
#   Version 3.17.11 - 9/29/26 - Ron Lockwood
#    Fixes #1334. Reopen the source project by its path so a project outside the standard FLEx Projects folder can be reopened.
#
#   Version 3.17.10 - 9/28/26 - Ron Lockwood
#    Come back to the tester after the Testbed Log Viewer or the Replacement Dictionary Editor closes, as the other launched tools already do.
#
#   Version 3.17.9 - 9/28/26 - Ron Lockwood
#    The Edit Testbed button now opens the Testbed Editor.
#
#   Version 3.17.8 - 9/8/26 - Ron Lockwood
#    Test the section-def-cats element for None rather than for truth.
#
#   Version 3.17.7 - 9/7/26 - Ron Lockwood
#    Fixes #1544. Read apertium_error.txt from the LiveRuleTester folder where make writes it instead of from the Build folder, so that a transfer error shows its contents, say which file was
#    looked in when there is nothing in it to show, and indent the rules file written for the tester so that the line numbers apertium reports in that error point at a rule.
#
#   Version 3.17.6 - 9/2/26 - Ron Lockwood
#    Save the copy of the transfer rules in Output\rule-file-history when a test is added to the testbed rather than on every Transfer, save every phase's rules for an advanced project, and convert a leftover rule-history folder from an earlier version.
#
#   Version 3.17.5 - 9/1/26 - Ron Lockwood
#    Use the shared APERTIUM_LOG_FILE constant from Testbed.py instead of defining the apertium_log.txt name a second time and documented that the log names must match the tester makefiles.
#
#   Version 3.17.4 - 9/1/26 - Ron Lockwood
#    Lint fix.
#
#   Version 3.17.3 - 9/1/26 - Ron Lockwood
#    Read the Apertium log with the shared Testbed.parseAppliedRulesLog instead of a second copy of the parsing. The execution log now shows only the units a rule really matched, names the rule
#    after them in parentheses, and no longer cuts a lexical unit short when a tag holds a slash, e.g. <1/3SG>.
#
#   Version 3.17.2 - 8/29/26 - Ron Lockwood
#    Replaced the prose description at the top with a code description block: overview, the sandbox folder, transfer, synthesis, color coding, objects and code structure.
#
#   Version 3.17.1 - 8/29/26 - Ron Lockwood
#    Have the Refresh Target Lexicon button do the extracting right away instead of waiting for the next synthesis.
#
#   Version 3.17 - 8/26/26 - Ron Lockwood
#    Bumped version.
#
#   Version 3.16.20 - 8/26/26 - Ron Lockwood
#    Drop the minimum height for the window. The previous fix makes the smallest panel heights useable.
#
#   Version 3.16.19 - 8/26/26 - Ron Lockwood
#    Let the splitter panels shrink to one line of text - no further (the source tabs were squashed to a few pixels) and no sooner (the rule execution panel wouldn't shrink).
#
#   Version 3.16.18 - 8/26/26 - Ron Lockwood
#    Keep the source zoom controls in place when the advanced options checkbox is clicked.
#
#   Version 3.16.17 - 8/21/26 - Ron Lockwood
#    Fixes #1500. Keep keyboard focus on the advanced-options checkbox after changing modes.
#
#   Version 3.16.16 - 7/28/26 - Ron Lockwood
#    Persist the splitter panel sizes in the TOML window-settings file, stored per mode (advanced/standard have different panel counts) and restored on open and across a mode switch.
#
#   Version 3.16.15 - 7/28/26 - Ron Lockwood
#    Wrap the main content areas in a vertical splitter so the user can drag to resize the source, rules, rule-execution, target and synthesis boxes.
#
#   Version 3.16.14 - 7/28/26 - Ron Lockwood
#    Select (highlight) the rule row when its check box or label is clicked, so it's clear which rule the up/down arrow buttons will move. This fixes a problem where no
#    selection was seen after clicking, but doing a up or down button actually moved the one that had been clicked on. I.e. it was selected but it didn't look like it.
#
#   Version 3.16.13 - 7/28/26 - Ron Lockwood
#    Consolidated duplicated code: an XXE launch helper, table-driven file selection in TransferClicked, a shared rule-move helper, and a hoisted rules-tab tail.
#
#   Version 3.16.12 - 7/28/26 - Ron Lockwood
#    Converted the remaining file open() calls to 'with' blocks and gave the file handles descriptive names.
#
#   Version 3.16.11 - 7/28/26 - Ron Lockwood
#    Renamed snake_case locals in TransferClicked/displayRules to camelCase to satisfy the naming-convention lint.
#
#   Version 3.16.10 - 7/28/26 - Ron Lockwood
#    Removed the ancient .aper fallback and opened the target-results and log files with 'with' blocks.
#
#   Version 3.16.9 - 7/28/26 - Ron Lockwood
#    Store the window settings file in TOML format (via tomllib/tomli_w) for better maintainability.
#
#   Version 3.16.8 - 7/28/26 - Ron Lockwood
#    Close and reopen the source project in MainFunction on restart so the cache is cleared and any source changes will get picked up.
#    This fixes a longstanding probelm where switching source texts or doing the refresh source lexicon had no effect.
#
#   Version 3.16.7 - 7/11/26 - Ron Lockwood
#    Restore the saved window size when switching between advanced and standard mode instead of clobbering it with programmatic resizes.
#
#   Version 3.16.6 - 6/30/26 - Ron Lockwood
#    Fixes #1397. Shortened file paths shown in user messages with Utils.shortenPathForDisplay().
#
#   Version 3.16.5 - 6/24/26 - Ron Lockwood
#    Pass the source DB to DoStampSynthesis.synthesize so One project mode names the lexicon files after the source project.
#
#   Version 3.16.4 - 6/24/26 - Ron Lockwood
#    Fixes #1134. Focus the active source-selection widget when the tool opens so the arrow keys work right away.
#
#   Version 3.16.3 - 6/19/26 - Ron Lockwood
#    Launch the new Python Rule Assistant (RuleAssistantPy) instead of the old Java version.
#
#   Version 3.16.2 - 6/9/26 - Laerke
#    Testbed improvements phase 1. Comment can now be added for a test.
#
#   Version 3.16.1 - 5/16/26 - Ron Lockwood
#    Fixes #1248. Clear the warning text box when the Transfer or Synthesize button is pressed.
#
#   Version 3.16 - 4/30/26 - Ron Lockwood
#    Bump to version 3.16.
#
#   Version 3.15.6 - 4/13/26 - Ron Lockwood
#    Fixes #1287. Use HermitCrab tools that get installed with FLEx.
#
#   Version 3.15.5 - 4/7/26 - Ron Lockwood
#    Take care of lint problems.
#
#   Version 3.15.4 - 4/1/26 - Ron Lockwood
#    Fixes #1271. Show Apertium error output in the Target text box.
#
#   Version 3.15.3 - 3/7/26 - Ron Lockwood
#    Overhaul of checkboxes against colored background using two different strategies.
#
#   Version 3.15.2 - 3/6/26 - Ron Lockwood
#    Upgraded to PyQt6 and Python 3.13.
#
#   Version 3.15.1 - 2/23/26 - Ron Lockwood
#    Fixes #1249. Correctly show the right sentence with checkboxes on restart of the LRT. 
#
#   Version 3.15 - 2/4/26 - Ron Lockwood
#    Fixes #1204. Do a delayed scroll to the selected source sentence in the list box 
#    so it gets centered in the viewable area. This is needed because the scroll was 
#    happening before the layout was done and so it was not scrolling to the right place.
#
#   Version 3.14.17 - 1/9/26 - Ron Lockwood
#    Fixes #1165. Set default buttons to a minimum size so they are not too small. 
#
#   Version 3.14.16 - 1/9/26 - Ron Lockwood
#    Fixes #1162. Only initialize the lexical units from the source sentences list if 
#    that 2nd tab has been selected. This avoids initializing lexical units unnecessarily which
#    allowed transfer to work on a fresh or cleaned install without checking word check boxes.
#    Also, default to selecting all rule checkboxes if none were saved. This means the tri-state
#    checkbox needs to be checked initially.
#
#   Version 3.14.15 - 12/11/25 - Ron Lockwood
#    Add a stylesheet to pad all but a few buttons with space left and right.
#    This makes the buttons look less cramped when the window is resized.
#
#   Version 3.14.14 - 11/28/25 - Ron Lockwood
#    Use a text edit for warnings so multiple lines can be shown with a scroll bar.
#
#   Version 3.14.13 - 11/28/25 - Ron Lockwood
#    Fixes #1103. Respond to arrow up and down in the sentence list box.
#
#   Version 3.14.12 - 8/13/25 - Ron Lockwood
#    Translate module name.
#
#   Version 3.14.11 - 7/31/25 - Ron Lockwood
#    Fixes #1032. Space between lexical units in the Execution Log.
#
#   Version 3.14.10 - 7/25/25 - Ron Lockwood
#    Fixes #1022. Use improved Apertium execution log.
#
#   Version 3.14.9 - 7/25/25 - Ron Lockwood
#    Fixes #324. Build a URL to the text involved so the user can double click to go to it.
#
#   Version 3.14.8 - 7/23/25 - Ron Lockwood
#    Fixes #1013. Show duplicate affix gloss warnings.
#
#   Version 3.14.7 - 7/5/25 - Ron Lockwood
#    Save the height and width in advanced and standard mode and restore them.
#
#   Version 3.14.6 - 7/5/25 - Ron Lockwood
#    Fixes #1012. Connect a Refresh Source Lexicon button to the source text combo box.
#    When clicked, the same source text will be reloaded.
#
#   Version 3.14.5 - 7/4/25 - Ron Lockwood
#    Fixes #1018. Use a tri-state checkbox above the Rule checkboxes to check or uncheck all.
#
#   Version 3.14.4 - 7/2/25 - Ron Lockwood
#    Show a tooltip when hovering over a source sentence. This will help the user see the full sentence, if the
#    combo box or list box is too narrow.
#
#   Version 3.14.3 - 7/1/25 - Ron Lockwood
#    Further fixes to elimnate blank space below checkboxes that caused a scroll bar to appear.
#    Add checkboxes to the custom layout each time we display it.
#
#   Version 3.14.2 - 6/25/25 - Ron Lockwood
#    Fix problem of check box scroll area not showing a scroll bar.
#
#   Version 3.14.1 - 6/19/25 - Ron Lockwood
#    Don't allow synthesis if the target text is empty or no words are selected.
#
#   Version 3.14 - 5/21/25 - Ron Lockwood
#    Added localization capability.
#
#   Version 3.13.3 - 6/2/25 - Ron Lockwood
#    Improved exception handling around use of the HermitCrab DLL.
# 
#   Version 3.13.2 - 4/9/25 - Ron Lockwood
#    Delete non-sentence-ending punctuation from the synthesis result before adding it to the testbed.
#    Also, apply Text Out rules to the sentence-ending punctuation if necessary.
#
#   Version 3.13.1 - 3/24/25 - Ron Lockwood
#    Reorganized to thin out Utils code.
#
#   Version 3.13 - 3/10/25 - Ron Lockwood
#    Bumped to 3.13.
#
#   Version 3.12.9 - 2/18/25 - Ron Lockwood
#    Fixes #892. Save check box states.
#
#   Version 3.12.8 - 2/17/25 - Ron Lockwood
#    Better handling of angle brackets. Improved escaping reserved Apertium characters
#    by making sure the character is not already escaped. This avoids double-escaping.
#
#   Version 3.12.7 - 2/11/25 - Ron Lockwood
#    Fixes #873. Prevent mismatches on LUs and synthesis result words when punctuation is there.
#    This is for when they want to add each word as its own test with the checkbox.
#
#   Version 3.12.6 - 1/10/25 - Ron Lockwood
#    Fixes #874. Use a system message box instead of a custom one.
#    Make it more readable for the user.
#
#   Version 3.12.5 - 1/10/25 - Ron Lockwood
#    Fixes #855. Don't clean up unknown words, if desired.
#    Make Apply Textout Rules invisible unless rules exist.
#
#   Version 3.12.4 - 1/10/25 - Ron Lockwood
#    Fixes #843. Fix bug of setting the HC dll's config file when it did not exist.
#
#   Version 3.12.3 - 1/6/25 - Ron Lockwood
#    Fixes #835. Don't crash when Apertium data is missing as Rule Assistant test data. Just don't show test data.
#
#   Version 3.12.2 - 12/4/24 - Ron Lockwood
#    Fixes #821. Escape reserved characters in the transfer rules generated for the LRT.
#
#   Version 3.12.1 - 11/27/24 - Ron Lockwood
#    Fixes #818. Call a dll for HC synthesis to speed up the process.
#
#   Version 3.12 - 11/2/24 - Ron Lockwood
#    Bumped to 3.12.
#
#   Version 3.11.6 - 10/26/24 - Ron Lockwood
#    Fixes #782. Change the Edit Replacement File button to launch the Replacement 
#    Dictionary Editor.
#
#   Version 3.11.5 - 10/26/24 - Ron Lockwood
#    Fixes #92. Run Apertium only on lexical units -- no punctuation.
#
#   Version 3.11.4 - 10/25/24 - Ron Lockwood
#    Fixes #737. Allow user to apply text out rules.
#    Fix bug where change to source text in top drop-down not being recognized.
#
#   Version 3.11.3 - 9/13/24 - Ron Lockwood
#    Added mixpanel logging.
#
#   Version 3.11.2 - 9/5/24 - Ron Lockwood
#    Escape Apertium lemmas when writing the data stream to a file.
#    Unescape Apertium lemmas when coming from a file for user display.
#
#   Version 3.11.1 - 8/30/24 - Ron Lockwood
#    apertium_transfer now gives additional info. in the trace -- namely the target lexical
#    unit. Remove this when outputting to the Rule Execution Information yellow box.
#
#   Version 3.11 - 8/20/24 - Ron Lockwood
#    Bumped to 3.11.
#
#   Version 3.10.12 - 5/3/24 - Ron Lockwood
#    Performance improvement. catalog target affixes was being called twice in many situations.
#
#   Version 3.10.11 - 4/22/24 - Ron Lockwood
#    Fixes #602. Rebuild of Biling. Lex. re-selects last sentence used.
#    Now it works more reliably regardless of the tab that was active.
#
#   Version 3.10.10 - 4/13/24 - Ron Lockwood
#    Fixes #399. Show **none** on the left size when the source language is in a RTL script.
#    Also make the tooltip size for all widgets the same as other widgets according to how much
#    the user has zoomed in or out.
#
#   Version 3.10.9 - 4/11/24 - Ron Lockwood
#    Bug fix for TreeTran use. Don't compare guid object to None.
#
#   Version 3.10.8 - 3/20/24 - Ron Lockwood
#    Refactoring to put changes to allow get interlinear parameter changes to all be in Utils
#
#   Version 3.10.7 - 3/20/24 - Ron Lockwood
#    Fixes #572. Allow user to ignore unanalyzed proper nouns.
#
#   Version 3.10.6 - 3/2/2024 - Ron Lockwood
#    Fixes #562 Fixes bug that says 'nothing selected' even though a sentence is selected.
#
#   Version 3.10.5 - 2/23/2024 - Ron Lockwood
#    Fixes #567 Fixes crash in Catalog Target Affixes when a lexeme form is null.
#
#   Version 3.10.4 - 1/27/2024 - Ron Lockwood
#    Include the LogInfo window in font increase/decrease.
#
#   Version 3.10.3 - 1/24/2024 - Ron Lockwood
#    Fixes #509. Catch all exceptions when reading the biling. lexion which now catches XML parse errors.
#
#   Version 3.10.2 - 1/21/2024 - Ron Lockwood
#    Fixes #549. Resize fonts in text boxes via zoom +/-. And save this info.
#
#   Version 3.10.1 - 1/6/2024 - Ron Lockwood
#    Fixes #533. Recheck the words that were checked on closing the tester.
#
#   2023 version history removed on 2/6/26
#
#   Earlier version history removed on 2/4/25.
#
#   OVERVIEW (AI generated, then edited)
#
#   This module lets the user run transfer rules and synthesis against a handful of hand-picked words or a sentence instead of against the whole text with all of the rules. That is what makes it
#   useful for finding out why a rule isn't doing what was expected: zero in on one word and one rule rather than hunting through the output of a full run. The module reads the interlinear data
#   for the configured source text, turns each sentence into a list of (surface form, data stream) pairs, and shows a window where the user checks off which source words or which sentence to
#   test and which transfer rules to apply. The Transfer button writes those source words out as an Apertium data stream and those rules out as a cut-down transfer rules file, runs the Apertium
#   tools over them, and shows the resulting target data stream together with the rule-execution log. The Synthesize button takes that target data stream the rest of the way to real target words
#   with either STAMP or HermitCrab. Neither FLEx project is changed - everything happens in files in a sandbox folder (Build\LiveRuleTester).
#
#   THE SANDBOX FOLDER
#
#   That folder holds a Makefile that drives the Apertium tools. The file names there are fixed, and the constants near the top of this module have to stay
#   identical with that Makefile. Transfer works with four of them: source_text.txt is the source data stream written from the words the user checked, transfer_rules.t1x is the trimmed rule file
#   holding only the checked rules, target_text.txt is what the Apertium tools produce, and apertium_log.txt is the rule-execution log that says which rules matched and applied. Alongside those
#   sits bilingual.dix, a copy of the real bilingual lexicon, always under that name because the Makefile expects it. Synthesis then adds target_affix_glosses.txt (the cataloged target affixes),
#   myText.ana (the target data stream converted to the format STAMP wants) and myText.txt (the synthesized result that lands in the Synthesized Text box). window.settings.txt in the same folder
#   is where the window state is saved between runs. Advanced mode brings in more files, since each extra transfer phase needs its own rule file, output file and log (transfer_rules.t2x and .t3x,
#   target_text1.txt and target_text2.txt, apertium_log2.txt and apertium_log3.txt), and choosing HermitCrab synthesis over STAMP adds the HermitCrab* files in place of myText.ana.
#
#   THE THREE WAYS TO PICK SOURCE WORDS
#
#   The Source tabs are three different routes to the same thing - the Apertium data stream string that Transfer will run, held in __lexicalUnits:
#    - Select Words. A sentence is picked in the combo box and a check box appears for each word in it. Checking or unchecking rebuilds __lexicalUnits from the checked words only. Each check
#      box carries a tooltip showing what the bilingual lexicon maps that word to, which is often the fastest way to see that a word is not linked yet.
#    - Select Sentences. A list of the whole text, one sentence per row. Clicking a row takes every word in that sentence.
#    - Manual (advanced mode only). The data stream is typed or pasted straight in. This is the way to test a lexical unit that isn't in the text at all, or to tweak one by hand.
#
#   getActiveLexicalUnits() is what the rest of the code asks rather than reading any of the boxes directly: it returns __lexicalUnits for the first two tabs and the contents of the manual box
#   for the third. MAX_CHECKBOXES check boxes are created once in __init__ and reused for every sentence, laid out by FlowLayout so they wrap like words in a paragraph as the panel is resized.
#
#   STARTING FROM A TEST
#
#   The Testbed Log Viewer and the Testbed Editor each have an Open in Live Rule Tester button that closes them and hands back a TestForTester (Lib/Testbed.py): the selected test's lexical units,
#   unescaped (getApertiumString(escape=False)) since TransferClicked escapes the lemmas itself, and its origin, the name of the text the test was made from. MainFunction passes it to RunModule,
#   which reads no text at all. It builds the Temporary Text instead: one sentence holding just the test's words, made by buildTemporarySentence, with each headword (minus its homograph number)
#   as the word on its check box. Once the window is built, selectTestWords opens the Select Words tab (and the transfer rules tab, where the source is chosen) with all the words checked, as if
#   the user had picked them. A test whose lexical units can't be parsed is reported, and the tester opens on the source text as usual. Looking for the test's words in the text it came from was
#   tried and dropped as too complex: the words may have been reanalyzed in FLEx since, or the test edited in the Testbed Editor, and the text may be gone.
#
#   The Temporary Text sits at the top of the source text combo box, above a separator. It is not a text in the project, so while it shows (temporaryTextOrigin is set) the tester is in a mode of
#   its own. It never goes into the Source Text Name setting: choosing it again in the combo box does nothing. Every button that closes the window to run another tool or restart (Rule Assistant,
#   Edit Testbed, View Testbed Log, Edit Replacement File, Refresh Source Project) is disabled, since the Temporary Text wouldn't be there when the tester came back, and the Rule Assistant would
#   build its test data from the text named in the setting rather than from these words. A test added from it gets the origin of the test it was made from rather than a made-up text name, and
#   closeEvent writes back the real text's saved sentence and words rather than the temporary ones. Choosing a real text in the combo box ends the mode, the usual way, with a restart.
#
#   WHAT THE TRANSFER BUTTON DOES
#
#   TransferClicked() is the heart of the tool. In order it: picks the source, rule, target and log file names for the phase being tested; writes the active lexical units to the source file,
#   dropping the punctuation between them (sentence punctuation still goes out) and putting a backslash before Apertium's reserved characters in each lemma; rebuilds the rule file's
#   section-rules element from the checked rules only, and if none are checked writes a dummy rule that matches a dummy category so the Apertium tools still have something valid to run;
#   writes that file indented one element per line and as decomposed unicode; substitutes any problem characters in the bilingual lexicon's symbols and in the rule file to match; and then runs the
#   Makefile. The indenting is not cosmetic: everything on one line makes every line number apertium reports say "line 1", which costs both the execution log's rule numbering and the line and
#   column an error names. If the tools fail, the contents of apertium_error.txt is shown in the target box instead of a result - that file is written by make into the LiveRuleTester folder it ran
#   in, not into Build itself, so it has to be read from there. Nothing is archived here - the copy of the rules that goes in Output\rule-file-history is saved by Add to Testbed, where it belongs
#   to a test worth keeping, rather than on every press of this button.
#
#   Rewriting the rule file is skipped unless rulesChanged or fixBilingLex says something actually changed, since that is the slow part. rulesChanged is set by rulesListClicked (any check,
#   uncheck or reorder) and fixBilingLex by a bilingual lexicon rebuild.
#
#   On success the target file is read and turned into color-coded html, the log file is read and processLogLines() picks out the 'Applied rule N' lines and colorizes the lexical units in
#   them, and both are put in their boxes. __convertIt is set so the next synthesis knows the target data stream is new.
#
#   WHAT THE SYNTHESIZE BUTTON DOES
#
#   Synthesis is four steps: catalog the affixes, extract the target lexicon, convert the target data stream, and then synthesize. The first three are slow, so each is skipped when it isn't
#   needed. Three flags say what still needs doing, all three starting out True in __init__:
#    - __doCatalog - catalog the target affixes (CatalogTargetAffixes) into target_affix_glosses.txt.
#    - __extractIt - extract the target lexicon: the STAMP dictionary files (DoStampSynthesis.extract_target_lex) or, for HermitCrab, the whole HermitCrab configuration file
#      (DoHermitCrabSynthesis.extractHermitCrabConfig).
#    - __convertIt - convert the target data stream to the .ana format STAMP wants (ConvertTextToSTAMPformat), which TransferClicked sets each time it produces a new target data stream.
#
#   The first two live in refreshTargetLexicon(), which both the Synthesize button and the Refresh Target Lexicon button call. The Refresh Target Lexicon button passes forceRebuild=True, so it
#   does the cataloging and extracting right then (behind an hourglass) rather than leaving a flag for the next synthesis, and it rebuilds even when the cached files look up to date. Doing it
#   there is what makes the synthesis that follows quick. Then comes the actual synthesis - synthesizeWithHermitCrab() or DoStampSynthesis.synthesize() - and the result is read back, optionally
#   run through the Text Out rules, and shown. An @ anywhere in the result means a form couldn't be synthesized, and that is what keeps the Add to Testbed button disabled.
#
#   For HermitCrab, setUpHermitCrab() gets the configuration file path and, the first time it is needed, loads the HCSynthByGloss DLL into self.HCdllObj, which is then kept for the rest of the
#   session, so only the first synthesis or refresh pays for loading it.
#
#   STANDARD AND ADVANCED
#
#   Two separate things are both called advanced and it is worth keeping them apart:
#    - advancedTransfer is about the data. loadTransferRules() sets it to True when the interchunk and postchunk rule files both exist, meaning this project uses Apertium's three-phase chunking
#      transfer. It decides which files each phase reads and writes, and whether the results are parsed as chunks or as ordinary lexical units.
#    - The Advanced options check box is about the window. AdvancedOptionsCheckboxClicked() shows or hides the widgets in advancedWidgetsList, adds or removes the Manual, Interchunk and
#      Postchunk tabs, and rearranges the splitter panels: in advanced mode the log box sits beside the rules list, in standard mode it drops into a panel of its own below them. Each mode has
#      its own remembered window size and panel heights.
#
#   In advanced mode each rules tab chains off the one before it, and rulesTabClicked() is what wires that up: switching to Interchunk loads the transfer phase's output as its source, and
#   switching to Postchunk loads the interchunk phase's output. That is why the results of each phase are held in their own members (__transferLexicalUnitsResult and friends).
#
#   COLOR CODING
#
#   The source, target and log boxes all show lexical units colored by processLexicalUnit() in Lib/Testbed.py, so one scheme covers all three:
#    - Black lemma with a blue first symbol (the grammatical category) and green symbols after it (affixes and features). The homograph and sense numbers become a subscript.
#    - Red lemma - the word was not found. These come back from the tools with an @ in front, which is stripped before display.
#    - Dark pink lemma with a pink UNK category - the tools didn't recognize the word at all.
#    - Orange - punctuation.
#    - Purple lemma, darker blue category and brighter green affixes - chunk format, which is what interchunk and postchunk data looks like. The different palette is so a glance tells chunk data
#      from ordinary data.
#
#   BUTTONS THAT CLOSE THE WINDOW
#
#   Several buttons can't do their work while this window is up, so they set a member, close the window, and let MainFunction() act on the return code RunModule() hands back:
#    - Changing the source text combo box, or the Refresh Source Project button, returns RESTART_MODULE. MainFunction() then closes and reopens the FLEx project - which is the point, since that
#      is what clears the cache so edits made in FLEx get picked up - and loops round to build the window again on the new text. It reopens the same FLExProject object in place, since FlexTools
#      holds a reference to it and closes it when the module finishes. With the Temporary Text showing, only the combo box works, and choosing the Temporary Text again does nothing (see STARTING
#      FROM A TEST).
#    - View Testbed Log returns START_LOG_VIEWER, Rule Assistant returns START_RULE_ASSISTANT, Edit Testbed returns START_TESTBED_EDITOR and Edit Replacement File returns
#      START_REPLACEMENT_EDITOR. For each of these MainFunction() runs the other tool and, once its window closes, restarts the tester. The Testbed Log Viewer and the Testbed Editor return a
#      test when they were closed with Open in Live Rule Tester, and the restarted tester starts on it (see STARTING FROM A TEST). All of these are disabled while the Temporary Text shows.
#
#   OTHER KEY FEATURES
#
#   Rebuild Bilingual Lexicon re-extracts the bilingual lexicon, which means closing and reopening the project, so it also saves and restores the sentence and word selection around it. It
#   reopens the same FLExProject object in place, because MainFunction() and FlexTools hold references to it - swapping in a new object would leave them with a closed project. The up
#   and down arrows reorder the rule in the highlighted row; that reorder only affects the copy written to the tester folder, so it is a way to try a different rule order without touching the
#   real rule file. The select-all check box above the rule list is tri-state and reflects the rules below it. Add to Testbed pairs the source lexical units with the synthesis result and writes
#   them into the testbed file, prompting before overwriting a test that has the same lexical units. It also asks for confirmation when a target_text*.txt file is newer than myText.txt, i.e.
#   the user transferred (perhaps for a different sentence) without synthesizing again, because the Synthesized Text box would then hold a stale result that would become the test's expected
#   result. The comparison is done in nanoseconds because users often click Transfer and Synthesize within the same second. Changing the selected sentence, words or manual entry clears
#   the result boxes and disables the button for the same reason (__ClearStuff), so a result can't be paired with a selection it didn't come from. It cleans the result up first: the RTL mark comes off, runs of spaces collapse, and
#   punctuation that isn't sentence punctuation is dropped (running the Text Out rules over the sentence punctuation first, if that box is checked, so the comparison is fair). Once a test really
#   has been added it also saves a copy of every phase's transfer rules in Output\rule-file-history, tagged test_added, so there is a record of the rules that produced the result the new test
#   now expects; see Lib/RuleFileHistory.py for the naming. Cancelling the overwrite prompt adds no test and so saves no copy. The zoom buttons
#   scale the source and target widget fonts independently. View Bilingual Lexicon and Edit Transfer Rules open those files in XMLmind XML Editor. Right-to-left text is detected by looking at
#   the first few sentences and again at each result, and the layout direction and RTL marks are set accordingly.
#
#   Nearly all of the window state is remembered between runs. closeEvent() writes window.settings.txt as TOML - which tabs were showing, the last sentence, the source text name, which rules
#   and which words were checked, the two font sizes, the three option check boxes, and the per-mode window dimensions and splitter panel heights - and __init__ reads it back inside a try so a
#   missing, older or malformed file just falls back to the defaults. The checked words are only restored when the saved source text name matches the text being opened. While the Temporary
#   Text shows, closeEvent writes back the real text's saved sentence, words and source tab unchanged.
#
#   OBJECTS
#
#   Besides Main there are five small support classes, none of which holds any of the tool's logic:
#    - SentenceList - the QAbstractListModel behind the sentence list and the sentence combo box. Each sentence is a list of (surface form, data stream) tuples; data() joins the surface forms
#      for display while getSent() hands the raw tuples back for the check boxes to work from. It also carries the one RTL flag for the whole text.
#    - FlowLayout and FlowContainer - a QLayout that places widgets left to right and wraps to the next line, plus the widget that holds it. Used for the word check boxes so they reflow when
#      the panel is resized; heightForWidth() is what lets the scroll area size itself correctly.
#    - CustomCheckBox and CheckboxDelegate - the word check boxes and the rule list check boxes respectively. Both draw their own 14-pixel indicator through paint_checkbox_indicator(), because
#      PyQt6's own indicator turns invisible on a colored background. The delegate also toggles on a click anywhere in the row and selects that row, since the selection highlight is what tells
#      the user which rule the up and down arrows will move.
#
#   Main itself owns Ui_LRTWindow (generated from Lib/Windows/LiveRuleTester.ui) and everything else: the three rule models, __ruleModel and __rulesElement pointing at whichever set the current
#   tab is showing, __bilingMap for the tooltips, the HermitCrab DLL object, and retVal, which RunModule() checks to find out whether initialization got far enough to show the window.
#
#   CODE STRUCTURE
#
#   Top to bottom the file goes: the docs dictionary FlexTools displays, the constants (the Makefile file names among them), firstLower(), the five support classes, Main, two module level
#   helpers, the return codes, the functions RunModule() uses to start on a test and to read the text (readTestLexicalUnits, buildTemporarySentence and getSentenceList), RunModule(),
#   MainFunction(), and the FlexToolsModule declaration at the very bottom that FlexTools looks for.
#
#   Main's methods fall into groups: window layout and geometry (buildResizeSplitter through positionZoomWidgets, plus AdvancedOptionsCheckboxClicked and the zoom and font functions); source
#   selection (listSentComboClicked, SourceCheckBoxClicked, listSentClicked, selectTestWords, sourceTextComboChanged, doLexicalUnitProcessing and the save/restore
#   check state helpers); the rules (loadTransferRules, displayRules,
#   rulesListClicked, SelectAllCheckBoxClicked, moveSelectedRule); the real work (TransferClicked, setUpHermitCrab, refreshTargetLexicon, SynthesizeButtonClicked, processLogLines); and the
#   testbed (AddTestbedButtonClicked and its helpers).
#
#   Control flow: FlexTools calls MainFunction(), which loops calling RunModule() for as long as it returns RESTART_MODULE, closing and reopening the project each time round. RunModule() reads
#   the settings, builds the Temporary Text if it was given a test (see STARTING FROM A TEST) or else has getSentenceList() get the interlinear data for the source text
#   (optionally reordered to match TreeTran results, if a TreeTran output file is configured) and flatten it into the segment list of (surface form, data stream) tuples, constructs Main,
#   checks the test's words if it was given one, shows it, and once the window closes turns the members the window set into one of the return codes.
#

import os
import re
import regex
import unicodedata
import copy
import xml.etree.ElementTree as ET
import shutil
import tomllib
from subprocess import call

from SIL.LCModel import * # type: ignore
from SIL.LCModel.Core.KernelInterfaces import ITsString, ITsStrBldr # type: ignore

from flextoolslib import * # type: ignore

from PyQt6 import QtCore, QtGui
from PyQt6.QtGui import QStandardItem, QStandardItemModel, QPainter, QPen, QBrush, QColor
from PyQt6.QtCore import QCoreApplication, Qt, QRect, QPoint, QEvent
from PyQt6.QtWidgets import QMessageBox, QMainWindow, QApplication, QCheckBox, QToolTip, QWidget, QLayout, QVBoxLayout, QSplitter, QAbstractItemView, QStyledItemDelegate, QStyleOptionViewItem

import Mixpanel
import InterlinData
import TextInOutUtils
from  Testbed import *
import RunApertium
import Utils
import ReadConfig
import CatalogTargetAffixes
import ConvertTextToSTAMPformat
import DoStampSynthesis
import DoHermitCrabSynthesis
import ExtractBilingualLexicon
import TestbedLogViewer
import RuleFileHistory
import OldRuleHistoryConversion  # TEMPORARY (old rule history conversion)

from LiveRuleTester import Ui_LRTWindow
import FTPaths

# Define _translate for convenience
_translate = QCoreApplication.translate
TRANSL_TS_NAME = 'LiveRuleTesterTool'

translators = []
app = QApplication.instance()

if app is None:
    app = QApplication(['FLExTrans'])

# This is just for translating the docs dictionary below
Utils.loadTranslations([TRANSL_TS_NAME], translators)

# libraries that we will load down in the main function
librariesToTranslate = ['ReadConfig', 'Utils', 'Mixpanel', 'LiveRuleTester', 'TextClasses', 'InterlinData', 'TextInOutUtils', 'Testbed', 'CatalogTargetAffixes', 
                        'ConvertTextToSTAMPformat', 'DoStampSynthesis', 'DoHermitCrabSynthesis', 'ExtractBilingualLexicon', 'TestbedLogViewer', 'RunApertium'] 

#----------------------------------------------------------------
# Documentation that the user sees:
docs = {FTM_Name       : _translate("LiveRuleTesterTool", "Live Rule Tester Tool"),
        FTM_Version    : "3.17.15",
        FTM_ModifiesDB : False,
        FTM_Synopsis   : _translate("LiveRuleTesterTool", "Test transfer rules and synthesis live against specific words."),
        FTM_Help       : "", 
        FTM_Description: _translate("LiveRuleTesterTool", 
"""The Live Rule Tester Tool is a tool that allows you to test source words or
sentences live against transfer rules. This tool is especially helpful for
finding out why transfer rules are not doing what you expect them to do.
You can zero in on the problem by selecting just one source word and applying
the pertinent transfer rule. In this way you don't have to run the whole system
against the whole text file and all transfer rules. You can also test that the
transfer results get synthesized correctly into target words. If you want, you
can add the source lexical items paired with the synthesis results to a testbed.
You can run the testbed to check that you are getting the results you expect.""")}

ZOOM_INCREASE_FACTOR = 1.15
TEXT_BOX_VERTICAL_PADDING = 8  # Space a text box needs above and below its text, over and above the frame: the document margin in the text edits, row padding in the list views.
ADVANCED_MODE_DEFAULT_DIMENSIONS = (1256, 656)
STANDARD_MODE_DEFAULT_DIMENSIONS = (628, 656)
SAMPLE_LOGIC = 'Sample logic'
MAX_CHECKBOXES = 100
LIVE_RULE_TESTER_FOLDER = 'LiveRuleTester'
TARGET_AFFIX_GLOSSES_FILE = 'target_affix_glosses.txt'
ANA_FILE = 'myText.ana'
SYNTHESIS_FILE = 'myText.txt'
WINDOWS_SETTINGS_FILE = 'window.settings.txt'
HC_PARSES_FILE = 'HermitCrabParses.txt'
HC_MASTER_FILE = 'HermitCrabMaster.txt'
HC_SURFACE_FORMS_FILE = 'HermitCrabSurfaceForms.txt'
ENVIR_VAR_FIELDWORKSDIR = 'FIELDWORKSDIR'

# These strings need to be identical with the makefiles in the LiveRuleTester folder - Makefile for standard transfer and Makefile.advanced for advanced transfer. Those two are installed there from
# Installer/InstallerResources/Makefiles (MakefileForLiveRuleTester and MakefileForLiveRuleTester.advanced), so a name changed here has to be changed in both of those source makefiles as well, or
# the tester will go looking for a file the Apertium tools never wrote.
SOURCE_APERT = 'source_text.txt'
RULE_FILE1 = 'transfer_rules.t1x'
TARGET_FILE1 = 'target_text1.txt'

# The three log file names likewise have to match the makefiles. MakefileForLiveRuleTester.advanced redirects each tool's standard error to a log of its own - transfer to apertium_log.txt,
# interchunk to apertium_log2.txt, postchunk to apertium_log3.txt - so that the execution log for a rules tab shows only the stage that tab ran. (The Build folder's Makefile.advanced works the
# other way: it appends all three stages to the one apertium_log.txt, since a full FLExTrans run wants the whole trace together.) The transfer-stage name is the one FLExTrans shares everywhere, so
# take it from Testbed.py rather than spelling the string out a second time.
LOG_FILE = APERTIUM_LOG_FILE

RULE_FILE2 = 'transfer_rules.t2x'
TARGET_FILE2 = 'target_text2.txt'
LOG_FILE2 = 'apertium_log2.txt'
RULE_FILE3 = 'transfer_rules.t3x'
TARGET_FILE = 'target_text.txt'
LOG_FILE3 = 'apertium_log3.txt'
BILING_FILE_IN_TESTER_FOLDER = 'bilingual.dix'
SENT_TAG = '<sent>'

def firstLower(myStr):

    if myStr:
        return myStr[0].lower() + myStr[1:]
    else:
        return myStr

class FlowLayout(QLayout):

    def __init__(self, parent=None, margin=1, spacing=3):

        super().__init__(parent)
        self.setContentsMargins(margin, margin, margin, margin)
        self.setSpacing(spacing)
        self.itemList = []

    def addItem(self, item):
        self.itemList.append(item)

    def count(self):
        return len(self.itemList)

    def itemAt(self, index):
        return self.itemList[index] if 0 <= index < len(self.itemList) else None

    def takeAt(self, index):
        return self.itemList.pop(index) if 0 <= index < len(self.itemList) else None

    def expandingDirections(self):
        return QtCore.Qt.Orientation(0)

    def hasHeightForWidth(self):
        return True

    def heightForWidth(self, width):

        x, y, line_height = 0, 0, 0

        for item in self.itemList:

            w = item.widget().sizeHint().width()
            h = item.widget().sizeHint().height()

            if x + w > width and x > 0:

                x = 0
                y += line_height + self.spacing()
                line_height = 0

            x += w + self.spacing()
            line_height = max(line_height, h)

        return y + line_height

    def setGeometry(self, rect):
        
        super().setGeometry(rect)
        is_rtl = (p := self.parentWidget()) is not None and p.layoutDirection() == QtCore.Qt.LayoutDirection.RightToLeft

        x = rect.width() if is_rtl else 0
        y = 0
        line_height = 0

        for item in self.itemList:

            widget = item.widget()
            hint = widget.sizeHint()

            if is_rtl:

                next_x = x - hint.width() - self.spacing()

                if next_x < 0:

                    x = rect.width()
                    y += line_height + self.spacing()
                    next_x = x - hint.width() - self.spacing()
                    line_height = 0

                item.setGeometry(QtCore.QRect(QtCore.QPoint(next_x, y), hint))
                x = next_x
            else:
                next_x = x + hint.width() + self.spacing()

                if next_x > rect.width():

                    x = 0
                    y += line_height + self.spacing()
                    next_x = x + hint.width() + self.spacing()
                    line_height = 0

                item.setGeometry(QtCore.QRect(QtCore.QPoint(x, y), hint))
                x = next_x

            line_height = max(line_height, hint.height())

    def sizeHint(self):
        return self.minimumSize()

    def minimumSize(self):
        return QtCore.QSize(20, self.heightForWidth(40))

class FlowContainer(QWidget):

    def __init__(self):

        super().__init__()
        self.layout = FlowLayout() # type: ignore
        self.setLayout(self.layout) # type: ignore

    def sizeHint(self):

        parent_widget = self.parentWidget()
        width = parent_widget.width() if parent_widget else 40
        height = self.layout.heightForWidth(width) # type: ignore
        return QtCore.QSize(width, height)

    def minimumSizeHint(self):

        parent_widget = self.parentWidget()
        width = parent_widget.width() if parent_widget else 40
        height = self.layout.heightForWidth(width) # type: ignore
        return QtCore.QSize(width, height)
    
# Model class for list of sentences.
class SentenceList(QtCore.QAbstractListModel):

    def __init__(self, myData = [], parent = None):
        QtCore.QAbstractListModel.__init__(self, parent)
        self.__localData = myData
        self.__RTL = False
    def getSent(self, sentNum):
        if sentNum not in range(0, len(self.__localData)):
            sentNum = 0
        return self.__localData[sentNum]
    def setRTL(self, val):
        self.__RTL = val
    def getRTL(self):
        return self.__RTL
    def rowCount(self, parent):
        return len(self.__localData)
    def data(self, index, role):
        
        if role == QtCore.Qt.ItemDataRole.DisplayRole or role == QtCore.Qt.ItemDataRole.ToolTipRole:

            value = self.joinTupParts(self.__localData[index.row()], 0)

            if self.getRTL():

                # Add a Unicode Right-to-Left mark to the beginning and end of the string
                value = '\u200F' + value + '\u200F'

            return value

    def setData(self, index, value, role = QtCore.Qt.ItemDataRole.EditRole):
        return True
    def joinTupParts(self, tupList, i):

        ret = ''

        for t in tupList:

            # don't put a space before sentence punctuation
            if len(t) > i+1 and re.search(SENT_TAG, t[i+1]):

                ret += t[i]
            else:
                ret += ' ' + t[i]

        return ret.lstrip()

# ── Shared checkbox drawing constants ─────────────────────────────────────────
CHKBOX_BOX  = 14   # indicator size in pixels
CHKBOX_PAD  = 4    # left margin before box (delegate only)
CHKBOX_GAP  = 6    # gap between box and text

def paint_checkbox_indicator(painter: QPainter, box_x: int, box_y: int,
                              checked: bool) -> None:
    """Draw a 14-px checkbox indicator at (box_x, box_y). Blue filled box + white tick when checked; white box + grey border when not.
    Caller is responsible for save/restore and setting RenderHint.Antialiasing.
    """
    s = CHKBOX_BOX
    box_rect = QRect(box_x, box_y, s, s)

    if checked:

        painter.setBrush(QBrush(QColor("#0078d4")))
        painter.setPen(QPen(QColor("#0078d4"), 1.5))
        painter.drawRoundedRect(box_rect, 3, 3)

        pen = QPen(QColor("white"), 1.8, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
        painter.setPen(pen)
        p1 = QPoint(box_x + int(s * 0.18), box_y + int(s * 0.50))
        p2 = QPoint(box_x + int(s * 0.42), box_y + int(s * 0.72))
        p3 = QPoint(box_x + int(s * 0.82), box_y + int(s * 0.28))
        painter.drawLine(p1, p2)
        painter.drawLine(p2, p3)
    else:
        painter.setBrush(QBrush(QColor("white")))
        painter.setPen(QPen(QColor("#999999"), 1.5))
        painter.drawRoundedRect(box_rect, 3, 3)


class CheckboxDelegate(QStyledItemDelegate):
    """Draws a 14-px checkbox with a white tick in a QListView. Fixes PyQt6 issue where checked indicator becomes invisible on colored backgrounds."""

    def sizeHint(self, option, index):

        sh = super().sizeHint(option, index)
        return sh.__class__(sh.width(), max(sh.height(), CHKBOX_BOX + 8))

    def paint(self, painter: QPainter, option: QStyleOptionViewItem, index):

        painter.save()

        from PyQt6.QtWidgets import QStyle
        is_selected = bool(option.state & QStyle.StateFlag.State_Selected)
        is_hover    = bool(option.state & QStyle.StateFlag.State_MouseOver)
        rect = option.rect

        # Background
        if is_selected:

            painter.fillRect(rect, option.palette.highlight())

        elif is_hover:

            painter.fillRect(rect, option.palette.highlight().color().lighter(190))
        else:
            painter.fillRect(rect, option.palette.base())

        # Indicator
        box_x = rect.left() + CHKBOX_PAD
        box_y = rect.top() + (rect.height() - CHKBOX_BOX) // 2
        checked = index.data(Qt.ItemDataRole.CheckStateRole) == Qt.CheckState.Checked.value
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        paint_checkbox_indicator(painter, box_x, box_y, checked)

        # Text
        text_x = box_x + CHKBOX_BOX + CHKBOX_GAP
        text_rect = QRect(text_x, rect.top(), rect.right() - text_x, rect.height())

        if is_selected:

            painter.setPen(QPen(option.palette.highlightedText().color()))
        else:
            painter.setPen(QPen(option.palette.text().color()))

        painter.setFont(option.font)
        painter.drawText(text_rect, Qt.AlignmentFlag.AlignVCenter, index.data(Qt.ItemDataRole.DisplayRole) or "")
        painter.restore()

    def editorEvent(self, event, model, option, index):
        """Toggle check state on click anywhere in the row."""

        if not index.isValid() or not event or not model:

            return False
        
        if event.type() == QEvent.Type.MouseButtonPress:

            # Select the clicked row so it shows the selection highlight. This handler consumes the press to toggle the check box, which suppresses the view's own click-to-select, so we select the row explicitly here. The highlight is critical: it shows which rule the up/down arrow buttons will move.
            view = self.parent()

            if isinstance(view, QAbstractItemView):

                view.setCurrentIndex(index)

            current = index.data(Qt.ItemDataRole.CheckStateRole)
            new_state = (Qt.CheckState.Unchecked if current == Qt.CheckState.Checked.value else Qt.CheckState.Checked)
            model.setData(index, new_state, Qt.ItemDataRole.CheckStateRole)
            return True
        
        if event.type() == QEvent.Type.MouseButtonRelease:

            return True  # consume to prevent base class double-toggle
        
        return super().editorEvent(event, model, option, index)


class CustomCheckBox(QCheckBox):
    """QCheckBox that paints its own indicator — same style as CheckboxDelegate. Fixes PyQt6 issue where the checked indicator is invisible on colored backgrounds."""

    def __init__(self, parent=None):

        super().__init__(parent)

        # Hide Qt's built-in indicator; we draw our own in paintEvent
        self.setStyleSheet("""
            QCheckBox { spacing: 0px; }
            QCheckBox::indicator { width: 0px; height: 0px; }
            QToolTip { background-color: white; color: black; border: 1px solid #999999; }
        """)

    def sizeHint(self):

        sh = super().sizeHint()
        text_w = self.fontMetrics().horizontalAdvance(self.text())
        return QtCore.QSize(CHKBOX_BOX + CHKBOX_GAP + text_w + 4, max(sh.height(), CHKBOX_BOX + 6))

    def mousePressEvent(self, event):

        """Toggle on click anywhere in the widget (box or text label)."""
        self.setChecked(not self.isChecked())
        self.clicked.emit(self.isChecked())

    def paintEvent(self, event):

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        box_y = (self.height() - CHKBOX_BOX) // 2
        paint_checkbox_indicator(painter, 0, box_y, self.isChecked())

        text_x = CHKBOX_BOX + CHKBOX_GAP
        text_rect = QRect(text_x, 0, self.width() - text_x, self.height())
        painter.setPen(QPen(self.palette().text().color()))
        painter.setFont(self.font())
        painter.drawText(text_rect, Qt.AlignmentFlag.AlignVCenter, self.text())

        painter.end()


class Main(QMainWindow):

    def __init__(self, sentence_list, bilingFile, sourceText, DB, configMap, report, sourceTextList, ruleCount=None, sentPunc='', temporaryTextOrigin=None):
        
        QMainWindow.__init__(self)
        self.ui = Ui_LRTWindow()
        self.ui.setupUi(self)

        self.__bilingFile = bilingFile
        self.__sourceText = sourceText
        self.__DB = DB
        Utils.loadSourceTextList(self.ui.SourceTextCombo, self.__sourceText, sourceTextList)

        # The origin of the test showing in the Temporary Text, or None when a real text is showing (see STARTING FROM A TEST).
        self.temporaryTextOrigin = temporaryTextOrigin

        if temporaryTextOrigin is not None:

            # Put the Temporary Text at the top of the list, above a separator, and show it.
            self.ui.SourceTextCombo.insertItem(0, _translate('LiveRuleTesterTool', 'Temporary Text'))
            self.ui.SourceTextCombo.insertSeparator(1)
            self.ui.SourceTextCombo.setCurrentIndex(0)

            # Turn off every button that closes the window to run another tool or restart: the Temporary Text wouldn't be there when the tester came back, and the Rule Assistant builds its
            # test data from the text in the Source Text Name setting, not from these words. The tooltip says why, since it shows on a disabled button.
            for button in [self.ui.startRuleAssistant, self.ui.editTestbedButton, self.ui.viewTestbedLogButton, self.ui.editReplacementButton, self.ui.refreshSourceLexiconButton]:

                button.setEnabled(False)
                button.setToolTip(_translate('LiveRuleTesterTool', 'This is not available while the Temporary Text is showing. Choose a text from the list to use it.'))

        self.__configMap = configMap
        self.__report = report
        self.__sentPunc = sentPunc
        self.__transfer_rules_file = None
        self.__replFile = None
        self.advancedTransfer = False
        self.__convertIt = True
        self.__extractIt = True
        self.__doCatalog = True
        self.rulesChanged = True
        self.fixBilingLex = True
        self.__bilingMap = {}
        self.nothingSelectedMsg = _translate('LiveRuleTesterTool', 'Nothing selected. Select at least one word or sentence.')

        self.setWindowIcon(QtGui.QIcon(os.path.join(FTPaths.TOOLS_DIR, 'FLExTransWindowIcon.ico')))

        self.__ruleModel = self.__transferModel = None
        self.__interChunkModel = None
        self.__postChunkModel = None
        self.__transferRulesElement = None
        self.__interchunkRulesElement = None
        self.__postchunkRulesElement = None
        self.TRIndex = None
        self.setStatusBar(None)
        self.__lexicalUnits = ''
        self.__transferHtmlResult = ''
        self.__transferLexicalUnitsResult = ''
        self.__tranferPrevSourceHtml = ''
        self.__tranferPrevSourceLUs = ''
        self.__interchunkHtmlResult = ''
        self.__interchunkLexicalUnitsResult = ''
        self.__interchunkPrevSource = ''
        self.__interchunkPrevSourceLUs = ''
        self.__postchunkPrevSource = ''
        self.__postchunkPrevSourceLUs = ''
        self.__prevTab = 0
        self.rulesCheckedList = []
        self.wordsCheckedList = []
        self.interChunkRulesCheckedList = []
        self.postChunkRulesCheckedList = []
        self.restartTester = False
        self.lastSentNum = -1
        self.startTestbedLogViewer = False
        self.startRuleAssistant = False
        self.startReplacementEditor = False
        self.startTestbedEditor = False
        self.HCdllObj = None
        self.lastSelectAllState = QtCore.Qt.CheckState.Unchecked
        self.standardModeDimensions = STANDARD_MODE_DEFAULT_DIMENSIONS
        self.advancedModeDimensions = ADVANCED_MODE_DEFAULT_DIMENSIONS

        # Saved splitter panel heights, kept per mode because the two modes have different panel counts (advanced has 4 panels, standard adds the rule-execution/log panel for 5). Empty
        # means "no saved sizes yet" - the splitter then falls back to the proportional reset in applySplitterStretch. Loaded from the settings file below and re-saved on close.
        self.standardModeSplitterSizes = []
        self.advancedModeSplitterSizes = []

        # True while AdvancedOptionsCheckboxClicked is rearranging the layout, so resizeEvent doesn't record the programmatic resizes it causes
        self.switchingModes = False

        self.advancedWidgetsList = [
            self.ui.rebuildBilingLexButton,
            self.ui.startRuleAssistant,
            self.ui.viewBilingualLexiconButton,
            self.ui.editReplacementButton,
            self.ui.upButton,
            self.ui.downButton,
            self.ui.editTransferRulesButton,
            self.ui.traceHermitCrabSynthesisCheckBox,
            self.ui.startRuleAssistant,
            self.ui.applyTextOutRulesCheckbox,
            self.ui.DoNotCleanupCheckbox,
            self.ui.editTestbedButton,
            self.ui.viewTestbedLogButton,
        ]

        # Add horizontal padding for all buttons in this window
        self.setStyleSheet("""
            QPushButton {
                padding-left: 8px;
                padding-right: 8px;
            }
            /* optional: keep small icon buttons compact */
            QPushButton#ZoomIncreaseTarget, QPushButton#ZoomDecreaseTarget,
            QPushButton#ZoomIncreaseSource, QPushButton#ZoomDecreaseSource  {
                padding-left: 0px;
                padding-right: 0px;
            }
        """)
        
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap(os.path.join(FTPaths.TOOLS_DIR, "UpArrow.png")), QtGui.QIcon.Mode.Normal, QtGui.QIcon.State.Off)
        self.ui.upButton.setIcon(icon)

        icon2 = QtGui.QIcon()
        icon2.addPixmap(QtGui.QPixmap(os.path.join(FTPaths.TOOLS_DIR, "DownArrow.png")), QtGui.QIcon.Mode.Normal, QtGui.QIcon.State.Off)
        self.ui.downButton.setIcon(icon2)

        # Tie controls to functions
        self.ui.TestButton.clicked.connect(self.TransferClicked)
        self.ui.listSentences.clicked.connect(self.listSentClicked)
        self.ui.listTransferRules.clicked.connect(self.rulesListClicked)
        self.ui.listInterChunkRules.clicked.connect(self.rulesListClicked)
        self.ui.listPostChunkRules.clicked.connect(self.rulesListClicked)
        self.ui.SentCombo.currentIndexChanged.connect(self.listSentComboClicked)
        self.ui.tabRules.currentChanged.connect(self.rulesTabClicked)
        self.ui.tabSource.currentChanged.connect(self.sourceTabClicked)
        self.ui.refreshButton.clicked.connect(self.RefreshClicked)
        self.ui.upButton.clicked.connect(self.UpButtonClicked)
        self.ui.downButton.clicked.connect(self.DownButtonClicked)
        self.ui.synthesizeButton.clicked.connect(self.SynthesizeButtonClicked)
        self.ui.refreshTargetLexiconButton.clicked.connect(self.RefreshTargetLexiconButtonClicked)
        self.ui.addToTestbedButton.clicked.connect(self.AddTestbedButtonClicked)
        self.ui.viewTestbedLogButton.clicked.connect(self.ViewTestbedLogButtonClicked)
        self.ui.editTestbedButton.clicked.connect(self.EditTestbedButtonClicked)
        self.ui.rebuildBilingLexButton.clicked.connect(self.RebuildBilingLexButtonClicked)
        self.ui.viewBilingualLexiconButton.clicked.connect(self.ViewBilingualLexiconButtonClicked)
        self.ui.editTransferRulesButton.clicked.connect(self.EditTransferRulesButtonClicked)
        self.ui.editReplacementButton.clicked.connect(self.EditReplacementButton)
        self.ui.SourceTextCombo.activated.connect(self.sourceTextComboChanged)
        self.ui.ManualEdit.textChanged.connect(self.ManualEditChanged)
        self.ui.ZoomIncreaseSource.clicked.connect(self.ZoomIncreaseSourceClicked)
        self.ui.ZoomDecreaseSource.clicked.connect(self.ZoomDecreaseSourceClicked)
        self.ui.ZoomIncreaseTarget.clicked.connect(self.ZoomIncreaseTargetClicked)
        self.ui.ZoomDecreaseTarget.clicked.connect(self.ZoomDecreaseTargetClicked)
        self.ui.startRuleAssistant.clicked.connect(self.OpenRuleAssistantClicked)
        self.ui.advancedOptionsCheckbox.clicked.connect(self.AdvancedOptionsCheckboxClicked)
        self.ui.selectAllCheckBox.clicked.connect(self.SelectAllCheckBoxClicked)
        self.ui.refreshSourceLexiconButton.clicked.connect(self.sourceTextComboChanged)

        # Align selectAllCheckBox to the bottom
        self.ui.horizontalLayout_9.setAlignment(self.ui.selectAllCheckBox, QtCore.Qt.AlignmentFlag.AlignBottom)

        # Set up paths to things.
        # Get parent folder of the folder flextools.ini is in and add \Build to it
        self.buildFolder = FTPaths.BUILD_DIR
        self.testerFolder = self.buildFolder + '\\' + LIVE_RULE_TESTER_FOLDER
        self.affixGlossPath = self.testerFolder + '\\' + TARGET_AFFIX_GLOSSES_FILE
        self.transferResultsPath = self.testerFolder + '\\' + TARGET_FILE
        self.targetAnaPath = self.testerFolder + '\\' + ANA_FILE
        self.synthesisFilePath = self.testerFolder + '\\' + SYNTHESIS_FILE
        self.windowsSettingsFile = self.testerFolder + '\\' + WINDOWS_SETTINGS_FILE
        self.parsesFile = self.testerFolder + '\\' + HC_PARSES_FILE
        self.HCmasterFile = self.testerFolder + '\\' + HC_MASTER_FILE
        self.surfaceFormsFile = self.testerFolder + '\\' + HC_SURFACE_FORMS_FILE

        # Create a bunch of check boxes to be arranged later
        self.__checkBoxList = []

        self.contentWidget = FlowContainer()

        for i in range(0, MAX_CHECKBOXES):

            myCheck = CustomCheckBox(self.contentWidget)
            myCheck.setVisible(False)
            myCheck.setProperty("myIndex", i)

            # connect to a function
            myCheck.clicked.connect(self.SourceCheckBoxClicked)

            # add it to the list
            self.__checkBoxList.append(myCheck)

        self.ui.scrollArea.setWidget(self.contentWidget)

        # Make sure we are on right tabs
        ruleTab = 0            # default to transfer rules tab
        sourceTab = 0          # default to source text tab
        selectWordsSentNum = 0 # default to first sentence
        savedSourceTextName = ''
        sourceFontSizeStr = ''
        targetFontSizeStr = ''

        # Clear text boxes and labels
        self.__ClearStuff()

        # Load the saved window settings from a TOML file to see which tabs, checkboxes, fonts, source text and window sizes were last used.
        # Wrap it all in a try so that a missing, older or malformed file just falls back to the defaults set above instead of crashing.
        try:
            with open(self.windowsSettingsFile, 'rb') as settingsFile:

                settings = tomllib.load(settingsFile)

            ruleTab = settings.get('rulesTab', 0)
            sourceTab = settings.get('sourceTab', 0)
            selectWordsSentNum = settings.get('lastSentNum', 0)
            savedSourceTextName = settings.get('sourceText', '')

            # The rule and word checkbox states are each stored as a list of 0/1 integers.
            self.rulesCheckedList = [int(val) for val in settings.get('rulesChecked', [])]
            self.wordsCheckedList = [int(val) for val in settings.get('wordsChecked', [])]

            # Font sizes are stored as floats, but the code below expects strings (an empty string means "no saved size").
            sourceFontSizeStr = str(settings['sourceFontSize']) if 'sourceFontSize' in settings else ''
            targetFontSizeStr = str(settings['targetFontSize']) if 'targetFontSize' in settings else ''

            # Restore the Apply Text Out rules, Do not clean up unknown words and Advanced options checkboxes.
            self.ui.applyTextOutRulesCheckbox.setChecked(settings.get('applyTextOutRules', False))
            self.ui.DoNotCleanupCheckbox.setChecked(settings.get('doNotCleanup', False))
            self.ui.advancedOptionsCheckbox.setChecked(settings.get('advancedOptions', False))

            # Window sizes are stored as [width, height] lists; only override the defaults when a valid pair is present.
            standardDims = settings.get('standardModeDimensions', [])

            if len(standardDims) == 2:

                self.standardModeDimensions = (int(standardDims[0]), int(standardDims[1]))

            advancedDims = settings.get('advancedModeDimensions', [])

            if len(advancedDims) == 2:

                self.advancedModeDimensions = (int(advancedDims[0]), int(advancedDims[1]))

            # Splitter panel heights are stored per mode as a list of pixel sizes (one per panel). Kept as ints; restoreOrResetSplitter only applies a set whose length matches the panels
            # actually present in the current mode, so a list from an older/other arrangement is harmlessly ignored.
            self.standardModeSplitterSizes = [int(size) for size in settings.get('standardModeSplitterSizes', [])]
            self.advancedModeSplitterSizes = [int(size) for size in settings.get('advancedModeSplitterSizes', [])]
        except:
            pass

        # Remember the real text's choices as they were saved. While the Temporary Text shows, closeEvent writes these back in place of the temporary sentence's, so the real text comes back
        # as the user left it.
        self.realTextSettings = {'sourceTab': sourceTab, 'lastSentNum': selectWordsSentNum, 'sourceText': savedSourceTextName, 'wordsChecked': list(self.wordsCheckedList)}

        # The Temporary Text has no saved choices of its own; selectTestWords picks its words once the window is built. A saved name of None matches no text, which keeps the restore code
        # below off the temporary sentence.
        if temporaryTextOrigin is not None:

            savedSourceTextName = None

        # Set which tab is shown
        self.ui.tabRules.setCurrentIndex(int(ruleTab))
        self.ui.tabSource.setCurrentIndex(int(sourceTab))

        # Get the path to the transfer rules file
        self.__transfer_rules_file = ReadConfig.getConfigVal(self.__configMap, ReadConfig.TRANSFER_RULES_FILE, self.__report, giveError=False)

        # If we don't find the transfer rules setting (from an older FLExTrans install perhaps), assume the transfer rules are in the top proj. folder.
        if not self.__transfer_rules_file:

            self.__transfer_rules_file = self.buildFolder + '\\..\\transfer_rules.t1x'

        # Parse the xml rules file and load the rules
        if not self.loadTransferRules():
            self.retVal = False
            self.close()
            return

        # Set the models
        self.__sentModel = SentenceList(sentence_list)

        # Check within the first 5 sentences if we have any RTL data and set the sentence list direction if needed
        found_rtl = False

        for i,mySent in enumerate(sentence_list):

            if found_rtl == True or i >= 5:
                break

            for myWordBundle in mySent:

                surface_form = myWordBundle[0]

                if self.hasRTLdata(surface_form):

                    self.ui.listSentences.setLayoutDirection(QtCore.Qt.LayoutDirection.RightToLeft)
                    self.ui.SentCombo.setLayoutDirection(QtCore.Qt.LayoutDirection.RightToLeft)
                    self.__sentModel.setRTL(True)
                    found_rtl = True
                    break

        if found_rtl:
            # this doesn't seem to be working
            self.ui.TargetTextEdit.setLayoutDirection(QtCore.Qt.LayoutDirection.RightToLeft)

        # Read the bilingual lexicon into a map. this has to come before the combo box clicking for the first sentence
        if self.ReadBilingualLexicon() == False:

            self.retVal = False
            self.close()
            return

        # Set the source and target widget font sizes
        if targetFontSizeStr and sourceFontSizeStr:

            try:
                self.setSourceWidgetsFont(float(sourceFontSizeStr))
                self.setTargetWidgetsFont(float(targetFontSizeStr))
            except:
                pass

        self.ui.listSentences.setModel(self.__sentModel)
        self.ui.SentCombo.setModel(self.__sentModel)
        selection_model = self.ui.listSentences.selectionModel()
        assert selection_model is not None
        selection_model.selectionChanged.connect(self.listSentClicked)
        
        # Do some initialization if we are on the list sentences tab
        if sourceTab == 1:

            # Only use the sentence number from saved values if the text is the same one that was last saved
            if savedSourceTextName != sourceText:

                selectWordsSentNum = 0

            # Set the index of the combo box and sentence list to what was saved before
            self.ui.SentCombo.setCurrentIndex(int(selectWordsSentNum))
            qIndex = self.__sentModel.createIndex(int(selectWordsSentNum), 0)
            self.ui.listSentences.setCurrentIndex(qIndex)

            # Scroll to the selected item and center it in the viewable area
            # Use a timer to delay the scroll so the view has time to layout properly
            QtCore.QTimer.singleShot(0, lambda: self.ui.listSentences.scrollTo(qIndex, QAbstractItemView.ScrollHint.PositionAtCenter))
            self.listSentClicked()

        if savedSourceTextName == sourceText and sourceTab == 0: # 0 means checkboxes with words

            # Set the index of the combo box to what was saved before
            self.ui.SentCombo.setCurrentIndex(int(selectWordsSentNum))

            # Check the saved words
            self.restoreCheckedWords()

        # Copy bilingual file to the tester folder
        try:
            # always name the local version bilingual.dix which is what the Makefile has
            shutil.copy(self.__bilingFile, os.path.join(self.testerFolder, BILING_FILE_IN_TESTER_FOLDER))

        except:
            QMessageBox.warning(self, _translate('LiveRuleTesterTool', 'Copy Error'), _translate('LiveRuleTesterTool', 'Could not copy the bilingual file to the folder: {0}. Please check that it exists.').format(self.testerFolder))
            self.retVal = False
            return

        # Get replacement file name.
        self.__replFile = ReadConfig.getConfigVal(self.__configMap, ReadConfig.BILINGUAL_DICT_REPLACEMENT_FILE, self.__report)

        if not self.__replFile:
            self.retVal = False
            self.close()
            return

        ## Testbed preparation
        # Disable buttons as needed.
        self.ui.addToTestbedButton.setEnabled(False)

        # Get the path to the testbed file
        testbedPath = ReadConfig.getConfigVal(self.__configMap, ReadConfig.TESTBED_FILE, self.__report, False)

        if not testbedPath:
            self.retVal = False
            self.close()

        self.__testbedPath = str(testbedPath)

        # Disable the edit testbed button if the testbed doesn't exist.
        if os.path.exists(self.__testbedPath) == False:
            self.ui.editTestbedButton.setEnabled(False)

        # See if we loaded any info on which rules were checked.
        if len(self.rulesCheckedList) > 0:

            # recheck the rules that we had saved
            self.restoreChecked()
        else:
            # Start out with all rules checked.
            self.checkThemAll()

        # Number the rules
        self.rulesListClicked(self.TRIndex)

        # Disable the View Testbed Log button if the testbed log doesn't exist
        testbedLog = ReadConfig.getConfigVal(self.__configMap, ReadConfig.TESTBED_RESULTS_FILE, self.__report)

        if not testbedLog:

            self.retVal = False
            self.close()
            return

        if os.path.exists(testbedLog) == False:

            self.ui.viewTestbedLogButton.setEnabled(False)

        # See if we are doing HermitCrab synthesis
        hermitCrabSynthesisYesNo = ReadConfig.getConfigVal(self.__configMap, ReadConfig.HERMIT_CRAB_SYNTHESIS, self.__report, giveError=False)

        if hermitCrabSynthesisYesNo == 'y':

            self.doHermitCrabSynthesisBool = True

        else:

            # Set HermitCrab tracing checkbox to hidden if we are doing STAMP synthesis
            self.ui.traceHermitCrabSynthesisCheckBox.hide()
            self.doHermitCrabSynthesisBool = False

        self.textOutElemTree = None

        self.manualTabText = self.ui.tabSource.tabText(2)
        self.interChunkTabText = self.ui.tabRules.tabText(1)
        self.postChunkTabText = self.ui.tabRules.tabText(2)

        # Let each content box shrink to one line of text, which is what bounds how far the splitter panels can be dragged closed. Do this before the splitter is built so the panels
        # start out with the right minimum heights.
        self.applyOneLineBoxMinimums()

        # Wrap the main content areas in a vertical splitter so the user can drag to resize them. Must happen before AdvancedOptionsCheckboxClicked, which
        # rearranges the splitter panels depending on the mode.
        self.buildResizeSplitter()

        # Hide the advanced widgets if needed
        self.AdvancedOptionsCheckboxClicked()

        # No explicit minimum height for the window: the layout's own minimum (the panels at one line of text each, plus the fixed rows above and below) is the limit, so the window can
        # be resized down far enough for every panel to actually reach that one line.
        self.retVal = True

    def oneLineBoxHeight(self, box):

        # The height this box needs in order to show one line of its text: the font's line height plus the frame it draws and the padding between frame and text. Measured from the box
        # rather than hard-coded so that a different UI font, or a zoom step (see setSourceWidgetsFont / setTargetWidgetsFont), still leaves a full line readable.
        metrics = QtGui.QFontMetrics(box.font())

        return metrics.lineSpacing() + 2 * box.frameWidth() + TEXT_BOX_VERTICAL_PADDING

    def applyOneLineBoxMinimums(self):

        # Give every scrolling box in the splitter panels an explicit minimum height of one line of text, so a splitter drag can shrink a panel down to a single readable line but no
        # further. This fixes two opposite problems. Qt's own minimum for a scrolling box (its minimumSizeHint) is around 70 pixels - it reserves room for a usable scroll bar - which
        # kept the rule execution panel from shrinking anywhere near as far as the others. Going the other way, tabSource and tabRules carried a hard 50 pixel minimum from the .ui, and
        # an explicit minimum replaces the calculated one rather than being combined with it, so the tab contents were squashed to a few pixels regardless of what they needed. Clearing
        # those two lets the tab widgets derive their minimum from the tab bar plus the boxes on the pages, which now ask for one line each.
        for box in [self.ui.scrollArea, self.ui.SelectedWordsEdit, self.ui.listSentences, self.ui.SelectedSentencesEdit, self.ui.ManualEdit,
                    self.ui.listTransferRules, self.ui.listInterChunkRules, self.ui.listPostChunkRules,
                    self.ui.LogEdit, self.ui.TargetTextEdit, self.ui.SynthTextEdit]:

            box.setMinimumHeight(self.oneLineBoxHeight(box))

        # Drop the .ui's fixed minimum on the two tab widgets so it can't override what their pages now ask for.
        self.ui.tabSource.setMinimumHeight(0)
        self.ui.tabRules.setMinimumHeight(0)

    def buildResizeSplitter(self):

        # Create a vertical QSplitter so the user can drag to resize the main content areas. Each content box is grouped with its header row into a panel,
        # so the draggable handles land between the boxes. In standard mode the panels are Source, Rules, Rule-execution/Log, Target and Synthesis (4 handles);
        # in advanced mode the log box moves up beside the rules, so the Rule-execution panel drops out and there are 3 handles. The fixed source-selection row
        # at the top and the button row at the bottom stay outside the splitter. Panel sizes are persisted per mode (see recordCurrentSplitterSizes / restoreOrResetSplitter); a mode with no
        # saved sizes yet resets to sensible proportions (applySplitterStretch).

        # Small helper that returns a panel container widget with a tight vertical layout to hold a header row plus its content box.
        def makePanel():

            panel = QWidget()
            layout = QVBoxLayout(panel)
            layout.setContentsMargins(0, 0, 0, 0)
            layout.setSpacing(2)

            return panel, layout

        self.panelSource, self.panelSourceLayout = makePanel()
        self.panelRules, self.panelRulesLayout = makePanel()
        self.panelRuleExec, self.panelRuleExecLayout = makePanel()
        self.panelTarget, self.panelTargetLayout = makePanel()
        self.panelSynth, self.panelSynthLayout = makePanel()

        # Pull the content rows out of the main vertical layout so we can regroup them. These references match the .ui's default (advanced) arrangement:
        # the log box sits beside the rules, so horizontalLayout_4 is the target header and there is no separate rule-execution panel yet.
        self.ui.verticalLayout.removeWidget(self.ui.tabSource)
        self.ui.verticalLayout.removeItem(self.ui.horizontalLayout_9)
        self.ui.verticalLayout.removeItem(self.ui.horizLayoutTransferRules)
        self.ui.verticalLayout.removeItem(self.ui.horizontalLayout_4)
        self.ui.verticalLayout.removeWidget(self.ui.TargetTextEdit)
        self.ui.verticalLayout.removeItem(self.ui.horizontalLayout_3)
        self.ui.verticalLayout.removeWidget(self.ui.SynthTextEdit)

        # Source panel: just the source tabs (the source-selection combo row stays fixed above the splitter).
        self.panelSourceLayout.addWidget(self.ui.tabSource)

        # Rules panel: the rule-selection header row and the transfer-rules tabs (in advanced mode the log box joins horizLayoutTransferRules beside the tabs).
        self.panelRulesLayout.addLayout(self.ui.horizontalLayout_9)
        self.panelRulesLayout.addLayout(self.ui.horizLayoutTransferRules)

        # Target panel: in the advanced default the action row (horizontalLayout_4) is the target header, followed by the target text box.
        self.panelTargetLayout.addLayout(self.ui.horizontalLayout_4)
        self.panelTargetLayout.addWidget(self.ui.TargetTextEdit)

        # Synthesis panel: the synthesized-text header row and the synthesized text box.
        self.panelSynthLayout.addLayout(self.ui.horizontalLayout_3)
        self.panelSynthLayout.addWidget(self.ui.SynthTextEdit)

        # The rule-execution/log panel starts empty (it only exists in standard mode); AdvancedOptionsCheckboxClicked fills and inserts it when needed.

        # Build the splitter with the panels visible in the advanced arrangement.
        self.vSplitter = QSplitter(QtCore.Qt.Orientation.Vertical)
        self.vSplitter.setChildrenCollapsible(False)  # a drag can shrink a box but not make it vanish entirely
        self.vSplitter.setHandleWidth(6)
        self.vSplitter.addWidget(self.panelSource)
        self.vSplitter.addWidget(self.panelRules)
        self.vSplitter.addWidget(self.panelTarget)
        self.vSplitter.addWidget(self.panelSynth)

        # Keep the handles invisible (no groove line); they stay draggable via the handle width set above. The cursor still changes to a resize cursor over them.
        self.vSplitter.setStyleSheet("QSplitter::handle { background: transparent; }")

        # Record the panel sizes whenever the user drags a handle, so they can be restored next open. (Window resizes redistribute the panels without emitting this signal; resizeEvent
        # captures those.)
        self.vSplitter.splitterMoved.connect(self.onSplitterMoved)

        # Insert the splitter into the main layout just below the fixed source-selection row (index 1) and above the fixed button row, and let it take the slack.
        self.ui.verticalLayout.insertWidget(1, self.vSplitter)
        self.ui.verticalLayout.setStretch(0, 0)
        self.ui.verticalLayout.setStretch(1, 1)
        self.ui.verticalLayout.setStretch(2, 0)

        self.applySplitterStretch()

    def applySplitterStretch(self):

        # Reset the splitter panels to sensible relative heights. Called after building the splitter and after each mode switch, because sizes aren't persisted
        # and a mode switch changes which panels are present. The weights are rough proportions; the user can drag from there. Stretch factors keep the
        # proportions when the window itself is resized, and setSizes gives a clean initial split. Keyed by id() so the panels currently in the splitter
        # (which Qt types as QWidget | None) look up cleanly.
        weightFor = {id(self.panelSource): 3, id(self.panelRules): 3, id(self.panelRuleExec): 2, id(self.panelTarget): 2, id(self.panelSynth): 2}

        weights = [weightFor.get(id(self.vSplitter.widget(i)), 1) for i in range(self.vSplitter.count())]
        total = sum(weights) or 1
        available = max(self.vSplitter.height(), 400)

        for i, weight in enumerate(weights):

            self.vSplitter.setStretchFactor(i, weight)

        self.vSplitter.setSizes([int(available * weight / total) for weight in weights])

    def currentModeSplitterSizes(self):

        # The saved splitter sizes belonging to whichever mode is active now. The two modes are stored separately because their panel counts differ (advanced 4, standard 5).
        return self.advancedModeSplitterSizes if self.ui.advancedOptionsCheckbox.isChecked() else self.standardModeSplitterSizes

    def recordCurrentSplitterSizes(self):

        # Remember the splitter's current panel heights in the active mode's slot, so a later mode switch or the next open can restore them. Called on a handle drag (onSplitterMoved) and
        # on a user window resize (resizeEvent).
        if self.ui.advancedOptionsCheckbox.isChecked():

            self.advancedModeSplitterSizes = self.vSplitter.sizes()
        else:

            self.standardModeSplitterSizes = self.vSplitter.sizes()

    def onSplitterMoved(self, pos, index):

        # A handle drag is a user action, so record the new sizes - unless a mode switch is rearranging the panels, whose programmatic changes aren't user intent (the same guard
        # resizeEvent uses for the window dimensions).
        if not self.switchingModes:

            self.recordCurrentSplitterSizes()

        # The drag moved the source tab's bottom edge, so re-position the floating source zoom controls on it. This happens in both modes, since only a window resize would
        # otherwise put them back.
        self.positionZoomWidgets()

    def restoreOrResetSplitter(self):

        # Restore the saved panel sizes for the current mode, or fall back to the proportional reset when there is no usable saved set. A saved set is used only when it has exactly one
        # size per panel currently in the splitter, so a set written under a different arrangement (or a settings file from before sizes were persisted) is ignored rather than misapplied.
        savedSizes = self.currentModeSplitterSizes()

        if len(savedSizes) == self.vSplitter.count():

            self.vSplitter.setSizes(savedSizes)
        else:

            self.applySplitterStretch()

        # The panel heights just changed, which moves the source tab's bottom edge, so the floating source zoom controls have to be re-positioned to follow it.
        self.positionZoomWidgets()

    def AdvancedOptionsCheckboxClicked(self):

        # Suppress dimension saving in resizeEvent while we rearrange the layout. The checkbox is already in the new state at this point, so the resize
        # events fired by the layout changes below would otherwise overwrite the new mode's saved dimensions before we restore them.
        self.switchingModes = True

        # Show or hide the advanced widgets and tabs
        if self.ui.advancedOptionsCheckbox.isChecked():

            for widget in self.advancedWidgetsList:

                widget.show()

            # Move the log edit box up beside the rules if it isn't already there (i.e. we're coming from standard mode). This collapses the separate
            # rule-execution panel: the action row becomes the target header and the log box shares horizLayoutTransferRules with the transfer-rules tabs.
            if self.ui.horizLayoutTransferRules.count() < 2:

                # Move LogEdit from the rule-execution panel to the right of the rules list.
                self.panelRuleExecLayout.removeWidget(self.ui.LogEdit)
                self.ui.horizLayoutTransferRules.insertWidget(1, self.ui.LogEdit)

                # Align ruleExecutionLabel to the right and move it from the action row to the end of the rule-selection header row.
                self.ui.ruleExecutionLabel.setAlignment(QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignBottom)
                self.ui.horizontalLayout_4.removeWidget(self.ui.ruleExecutionLabel)
                self.ui.horizontalLayout_9.addWidget(self.ui.ruleExecutionLabel)

                # Move the action row (horizontalLayout_4) from the rule-execution panel to the top of the target panel, so it heads the target text box.
                self.panelRuleExecLayout.removeItem(self.ui.horizontalLayout_4)
                self.panelTargetLayout.insertLayout(0, self.ui.horizontalLayout_4)

                # Move the "Target Text" label from the target panel into the action row (it shares that row with the Transfer button in advanced mode).
                self.panelTargetLayout.removeWidget(self.ui.targetTextLabel)
                self.ui.horizontalLayout_4.insertWidget(0, self.ui.targetTextLabel)

                # The rule-execution panel is now empty, so take it out of the splitter.
                self.panelRuleExec.setParent(None)

            # Add advanced tabs
            self.ui.tabSource.insertTab(2, self.ui.tab_manual_entry, self.manualTabText)
            self.ui.tabRules.insertTab(1, self.ui.tab_interchunk_rules, self.interChunkTabText)
            self.ui.tabRules.insertTab(2, self.ui.tab_postchunk_rules, self.postChunkTabText)

            # Restore the advanced mode window size
            self.restoreModeDimensions(self.advancedModeDimensions[0], self.advancedModeDimensions[1])

            # If we are doing HermitCrab synthesis, show the checkbox
            if not self.doHermitCrabSynthesisBool:

                self.ui.traceHermitCrabSynthesisCheckBox.hide()

            # See if we have a Text Out Rules file so we know whether to show the text out checkbox
            self.ui.applyTextOutRulesCheckbox.hide()
            textOutRulesFile = ReadConfig.getConfigVal(self.__configMap, ReadConfig.TEXT_OUT_RULES_FILE, self.__report, giveError=False)

            if textOutRulesFile:

                # Check if the file exists.
                if os.path.exists(textOutRulesFile):

                    try:
                        self.textOutElemTree = ET.parse(textOutRulesFile)
                        self.ui.applyTextOutRulesCheckbox.show()
                    except:
                        pass

            # Show the Do not clean up... checkbox if the applicable setting is not 'y'
            if not ReadConfig.getConfigVal(self.__configMap, ReadConfig.CLEANUP_UNKNOWN_WORDS, self.__report, giveError=False) == 'y':

                self.ui.DoNotCleanupCheckbox.hide()

        # Not advanced options, hide the widgets and tabs
        else:
            for widget in self.advancedWidgetsList:

                widget.hide()

            # Split the log box out into its own rule-execution panel below the rules if it's still beside them (i.e. we're coming from advanced mode). The
            # action row moves down to head the log box, the "Target Text" label becomes the target panel's own header again, and the panel rejoins the splitter.
            if self.ui.horizLayoutTransferRules.count() > 1:

                # Align ruleExecutionLabel to the left and move it from the rule-selection header back to the front of the action row.
                self.ui.ruleExecutionLabel.setAlignment(QtCore.Qt.AlignmentFlag.AlignLeft | QtCore.Qt.AlignmentFlag.AlignBottom)
                self.ui.horizontalLayout_9.removeWidget(self.ui.ruleExecutionLabel)
                self.ui.horizontalLayout_4.insertWidget(0, self.ui.ruleExecutionLabel)

                # Take the "Target Text" label out of the action row; it becomes the target panel's own header once the action row moves away.
                self.ui.horizontalLayout_4.removeWidget(self.ui.targetTextLabel)

                # Move the action row (horizontalLayout_4) from the target panel to the rule-execution panel (it heads the log box in standard mode).
                self.panelTargetLayout.removeItem(self.ui.horizontalLayout_4)
                self.panelRuleExecLayout.addLayout(self.ui.horizontalLayout_4)

                # Put the "Target Text" label back as the top of the target panel.
                self.panelTargetLayout.insertWidget(0, self.ui.targetTextLabel)

                # Move LogEdit from beside the rules down into the rule-execution panel, below the action row.
                self.ui.horizLayoutTransferRules.removeWidget(self.ui.LogEdit)
                self.panelRuleExecLayout.addWidget(self.ui.LogEdit)

                # Insert the rule-execution panel into the splitter between the rules panel (index 1) and the target panel.
                self.vSplitter.insertWidget(2, self.panelRuleExec)

            # Remove advanced tabs
            self.ui.tabSource.removeTab(2) # Remove Manual tab
            self.ui.tabRules.removeTab(2)  # Remove the PostChunk tab
            self.ui.tabRules.removeTab(1)  # Remove the InterChunk tab

            # Restore the standard mode window size. Do this after removing the tabs so the advanced layout's larger minimum size can't clamp the resize.
            self.restoreModeDimensions(self.standardModeDimensions[0], self.standardModeDimensions[1])

        # Restore this mode's saved panel sizes (or reset to proportions if it has none yet) for the panels now present.
        self.restoreOrResetSplitter()

        # Done rearranging, let resizeEvent record dimensions again
        self.switchingModes = False

        # Re-position the floating source zoom controls once the event loop has applied the new layout. The resize events fired while switching modes above position them against
        # geometry that is still mid-rearrangement, which left them stranded off the source tab - they looked like they had disappeared until the next window resize put them back.
        QtCore.QTimer.singleShot(0, self.positionZoomWidgets)

        # Keep arrow keys from changing the source text after the layout switch moves focus to the source text combo box.
        self.ui.advancedOptionsCheckbox.setFocus()

    def restoreModeDimensions(self, width, height):

        # Force the layout to recalculate its minimum size right now. Qt normally defers this until the event loop runs, so without this the window would
        # still carry the previous mode's larger minimum size and the resize below would get clamped to it (e.g. standard mode coming back wider than saved).
        mainLayout = self.layout()

        if mainLayout:

            mainLayout.invalidate()
            mainLayout.activate()

        self.resize(width, height)

        # If the resize still got clamped because some layout recalculation was pending, retry once after the event loop has settled
        if self.isVisible() and (self.width(), self.height()) != (width, height):

            QtCore.QTimer.singleShot(0, lambda: self.retryRestoreDimensions(width, height))

    def retryRestoreDimensions(self, width, height):

        # Deferred second attempt from restoreModeDimensions. This runs after AdvancedOptionsCheckboxClicked has finished, so guard resizeEvent again
        # to keep this programmatic resize from being recorded as a user-driven one.
        self.switchingModes = True
        self.resize(width, height)
        self.switchingModes = False

    def resizeEvent(self, event):
        super().resizeEvent(event)

        # Only record the dimensions for user-driven resizes. Programmatic resizes during a mode switch would clobber the saved dimensions we're restoring.
        if not self.switchingModes:

            if self.ui.advancedOptionsCheckbox.isChecked():

                # Save the dimensions of the advanced mode
                self.advancedModeDimensions = (self.width(), self.height())
            else:

                # Save the dimensions of the standard mode
                self.standardModeDimensions = (self.width(), self.height())

            # A window resize redistributes the splitter panels without emitting splitterMoved, so capture the new panel sizes here too (once the splitter exists) to keep the saved set
            # current for the next mode switch or open.
            if getattr(self, 'vSplitter', None) is not None:

                self.recordCurrentSplitterSizes()

        self.positionZoomWidgets()

    def showEvent(self, event):

        super().showEvent(event)
        self.positionZoomWidgets()

        # The first time the window is shown, move keyboard focus off the source text combo box and onto the active source-selection widget. This lets the
        # arrow keys navigate the selection right away instead of changing the source text (issue #1134). We do this in showEvent rather than __init__, and
        # defer it with a 0 ms timer, because Qt gives focus to the first widget in the tab order as the window is shown, which would override an earlier change.
        if not getattr(self, 'sourceFocusInitialized', False):

            self.sourceFocusInitialized = True
            QtCore.QTimer.singleShot(0, self.setFocusToActiveSourceTab)

            # Now that the window is at its real size, apply this mode's saved panel sizes (or a clean proportional split if it has none). At build time the splitter had no height, so an
            # early proportional split was computed against a fallback height; redoing it here, deferred so the final window size is in effect, gives the correct sizes on first paint.
            QtCore.QTimer.singleShot(0, self.restoreOrResetSplitter)

    def positionZoomWidgets(self):

        # The source zoom buttons float over the bottom-right corner of the source tab area. The source tab now lives inside a QSplitter panel rather than
        # directly in the window layout, so map its bottom edge into the zoom buttons' own parent coordinate space; otherwise the coordinates would be
        # relative to the panel and the buttons would be mispositioned.
        zoomParent = self.ui.ZoomDecreaseSource.parentWidget()

        if zoomParent is None:

            return

        tabBottom = self.ui.tabSource.mapTo(zoomParent, QPoint(0, self.ui.tabSource.height()))
        x = zoomParent.width() - 8 - self.ui.ZoomDecreaseSource.width()
        y = tabBottom.y() - self.ui.ZoomDecreaseSource.height()
        self.ui.ZoomDecreaseSource.move(x, y)
        self.ui.ZoomIncreaseSource.move(x-23, y)
        self.ui.ZoomLabel_2.move(x-23-184, y)

        # These are free-floating children of the central widget rather than layout items, so re-assert their stacking order. A mode switch reparents widgets in and out of the
        # layouts around them, which can otherwise leave them behind a sibling and looking like they vanished.
        self.ui.ZoomLabel_2.raise_()
        self.ui.ZoomIncreaseSource.raise_()
        self.ui.ZoomDecreaseSource.raise_()
        
    def sourceTextComboChanged(self):

        # Choosing the Temporary Text again changes nothing. It isn't a text in the project, so it must never go into the Source Text Name setting.
        if self.temporaryTextOrigin is not None and self.ui.SourceTextCombo.currentIndex() == 0:

            return

        self.restartTester = True

        # Update the source text setting in the config file
        ReadConfig.writeConfigValue(self.__report, ReadConfig.SOURCE_TEXT_NAME, self.ui.SourceTextCombo.currentText())

        # Set the global variable
        FTPaths.CURRENT_SRC_TEXT = self.ui.SourceTextCombo.currentText() # type: ignore

        # Have FlexTools refresh the status bar
        refreshStatusbar()

        # Close the tool and it will restart
        self.close()

    # Read the bilingual lexicon and make a map from source entries to one or more target entries
    def ReadBilingualLexicon(self):

        # Clear the map
        self.__bilingMap.clear()

        # Read the XML file
        try:
            bilingEtree = ET.parse(self.__bilingFile)

        except:

            # Try and build the bilingual lexicon
            if self.ExtractBilingLex() == False:
                return False

        # try to read the XML file again
        try:
            bilingEtree = ET.parse(self.__bilingFile)

        except IOError:

            QMessageBox.warning(self, _translate('LiveRuleTesterTool', 'Read Error'), _translate('LiveRuleTesterTool', 'Bilingual file: {0} could not be read.').format(self.__bilingFile))
            return False

        # Get the root node
        bilingRoot = bilingEtree.getroot()

        def tagSequence(node):

            return [s.attrib['n'] for s in node.iter('s')]

        # Loop through all the bilingual entries
        for entry in bilingRoot.iter('e'):

            ## <e> (entry) should either have <p><l>abc</l><r>xyz</r></p>) or <i> (p = pair, l = left, r = right)

            # Get the left part
            left = entry.find('p/l')

            # If we can't find it, it must be an <i> (identity), skip it
            if left == None:

                continue

            # Get the right part
            right = entry.find('p/r')

            # Get just the text part of the left entry. Note: it's not as easy as left.text
            key = getXMLEntryText(left)

            # See if we have the source entry already
            if key not in self.__bilingMap:

                self.__bilingMap[key] = [(left, right)]
            else:
                if tagSequence(left) == tagSequence(self.__bilingMap[key][0][0]):

                    # The current entry has the same source language tags as the first entry with this lemma in the file, so it's a replacement, and we should use the later one.
                    self.__bilingMap[key][0] = (left, right)
                else:
                    self.__bilingMap[key].append((left, right))

        return True

    def launchInXXE(self, filePath, notFoundMsg):

        # Warn and bail if the file isn't there. The caller supplies its own (already translated) not-found message so each file type keeps its specific wording.
        if not filePath or not os.path.exists(filePath):

            QMessageBox.warning(self, _translate('LiveRuleTesterTool', 'Not Found Error'), notFoundMsg)
            return

        # Launch the XMLmind XML Editor (xxe) on the file.
        xxe = os.path.join(os.environ['ProgramFiles(x86)'], 'XMLmind_XML_Editor', 'bin', 'xxe.exe')
        call([xxe, filePath])

    def ViewBilingualLexiconButtonClicked(self):

        self.launchInXXE(self.__bilingFile, _translate('LiveRuleTesterTool', 'Bilingual file: {0} does not exist.').format(self.__bilingFile))

    def EditTransferRulesButtonClicked(self):

        self.launchInXXE(self.__transfer_rules_file, _translate('LiveRuleTesterTool', 'Transfer rule file: {0} does not exist.').format(self.__transfer_rules_file or ''))

    def EditReplacementButton(self):

        self.startReplacementEditor = True

        # Close the tool and it will restart
        self.close()

    def checkThemAll(self):

        self.ui.selectAllCheckBox.setCheckState(QtCore.Qt.CheckState.Checked)

        if self.advancedTransfer:
            
            self.__ruleModel = self.__interChunkModel
            self.__rulesElement = self.__interchunkRulesElement
            self.SelectAllCheckBoxClicked()
            self.__ruleModel = self.__postChunkModel
            self.__rulesElement = self.__postchunkRulesElement
            self.SelectAllCheckBoxClicked()
            self.__ruleModel = self.__transferModel
            self.__rulesElement = self.__transferRulesElement
            self.SelectAllCheckBoxClicked()
        else:
            self.SelectAllCheckBoxClicked()

    def getLexUnitObjsFromString(self, lexUnitStr):
        # Initialize a Parser object
        lexParser = LexicalUnitParser(lexUnitStr)

        # Check for badly formed lexical units
        if lexParser.isWellFormed() == False:
            QMessageBox.warning(self, _translate('LiveRuleTesterTool', 'Lexical unit error'), _translate('LiveRuleTesterTool', 'The lexical unit(s) is/are incorrectly formed.'))
            return None

        # Get the lexical units from the parser
        return lexParser.getLexicalUnits()

    def buildTestNodeFromInput(self, lexUnitList, synthesisResult, comment):
        # Get the name of the text this lu came from. The Temporary Text isn't a text, so a test added from it keeps the origin of the test it was made from.
        origin = self.temporaryTextOrigin if self.temporaryTextOrigin is not None else self.__sourceText

        # Initialize a Test XML object and fill out its data given a list of
        # lexical units and a result from the synthesis step
        myObj = TestbedTestXMLObject(lexUnitList, origin, synthesisResult, comment=comment)

        return myObj

    def ExtractBilingLex(self):

        # Extract the bilingual lexicon
        errorList = ExtractBilingualLexicon.extract_bilingual_lex(self.__DB, self.__configMap)

        # check for fatal errors
        fatal, msg = Utils.checkForFatalError(errorList, None)

        if fatal:
            QMessageBox.warning(self, _translate('LiveRuleTesterTool', 'Extract Bilingual Lexicon Error'), _translate('LiveRuleTesterTool', '{0}\nRun the Extract Bilingual Lexicon module separately for more details.').format(msg))
            return False

        self.__report.Info(_translate('LiveRuleTesterTool', 'Built the bilingual lexicon.'))
        return True

    def RebuildBilingLexButtonClicked(self):

        self.setCursor(QtCore.Qt.CursorShape.WaitCursor)

        self.fixBilingLex = True

        # Save the last sentence number
        if self.ui.tabSource.currentIndex() == 0: # check boxes

            # Save the checked words state
            self.saveCheckedWords()
            self.lastSentNum = self.ui.SentCombo.currentIndex()

        elif self.ui.tabSource.currentIndex() == 1: # sentence list

            self.lastSentNum = self.ui.listSentences.currentIndex().row()

        # Open the project fresh. Use the project's path, since the bare name can't be opened when the project is outside the standard FLEx Projects folder.
        projname = Utils.projectOpenName(self.__DB)

        # Keep the same write mode the project was opened with, since the tools launched from here after this (e.g. the Testbed Editor) use this same project.
        writeEnabled = getattr(self.__DB, 'writeEnabled', False)

        # Close and reopen the same FLExProject object rather than making a new one. MainFunction (and FlexTools) hold a reference to this object, so a new object would leave
        # them holding a closed project, and launching the Testbed Editor or Rule Assistant afterwards would crash with "'FLExProject' object has no attribute 'project'".
        self.__DB.CloseProject()
        self.__DB.OpenProject(projname, writeEnabled=writeEnabled)

        # Try and build the bilingual lexicon
        if self.ExtractBilingLex() == False:
            return

        # Reload the bilingual map for showing tooltips
        if self.ReadBilingualLexicon() == False:
            return

        # Copy bilingual file to the tester folder
        try:
            # always name the local version bilingual.dix which is what the Makefile has
            shutil.copy(self.__bilingFile, os.path.join(self.testerFolder, 'bilingual.dix'))
        except:
            QMessageBox.warning(self, _translate('LiveRuleTesterTool', 'Copy Error'), _translate('LiveRuleTesterTool', 'Could not copy the bilingual file to the folder: {0}. Please check that it exists.').format(self.testerFolder))
            self.retVal = False
            return

        # Make sure the last sentence used gets selected.
        self.sourceTabClicked()

        # Re-check the words that had been checked, if we were on Select Words view.
        if self.ui.tabSource.currentIndex() == 0:

            self.restoreCheckedWords()

        self.__ClearStuff()

        self.unsetCursor()

    def ViewTestbedLogButtonClicked(self):

        self.startTestbedLogViewer = True

        # Close the tool and it will restart
        self.close()

    def OpenRuleAssistantClicked(self):
        self.startRuleAssistant = True
        self.close()

    def EditTestbedButtonClicked(self):

        # Close the tool and MainFunction() will run the Testbed Editor and then restart the tester
        self.startTestbedEditor = True
        self.close()

    def ShowOverwritePrompt(self, luStr, showAllButtons=True):

        msgBox = QMessageBox(self)
        msgBox.setWindowTitle(_translate('LiveRuleTesterTool', 'Test Exists'))
        msgBox.setText(_translate('LiveRuleTesterTool', 'There is a test that already exists in the testbed that matches the lexical unit:\n\n{0}\n\nDo you want to overwrite it?').format(luStr))
        
        # Add custom buttons based on the parameter
        if showAllButtons:

            msgBox.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.YesToAll | QMessageBox.StandardButton.No | QMessageBox.StandardButton.NoToAll)
        else:
            msgBox.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        
        msgBox.setDefaultButton(QMessageBox.StandardButton.Yes)
        
        # Find the buttons and set a minimum width/height
        for button in msgBox.buttons():

            button.setMinimumSize(75, 23)

        # Show the dialog and get the user's response
        result = msgBox.exec()
        return result
        
    def removeSentLUs(self, luObjList):

        # Go throught the list in reverse and remove <sent> LU objects.
        for i in range(len(luObjList) - 1, -1, -1):

            if luObjList[i].getGramCat() == 'sent':

                luObjList.pop(i)
        return
    
    def removeNonSentencePunctuation(self, inputStr, sentencePunctuation):

        errMsg = ''

        # Extract all punctuation characters 
        allPunctuation = set(regex.findall(r'\p{P}', inputStr))

        # If the user is applying text out rules, we need to convert the sentence-ending punctuation with the same rules before we filter them out.
        if self.ui.applyTextOutRulesCheckbox.isChecked() and self.textOutElemTree and inputStr:
            
            sentencePunctuation, errMsg = TextInOutUtils.applySearchReplaceRules(sentencePunctuation, self.textOutElemTree)

            if errMsg:

                return "", errMsg

        # Filter out sentence-ending punctuation
        sentencePunctuation = sentencePunctuation or []
        nonSentencePunctuation = allPunctuation - set(sentencePunctuation)
        
        if nonSentencePunctuation:

            # Create a regex pattern to match non-sentence-ending punctuation
            pattern = f"[{regex.escape(''.join(nonSentencePunctuation))}]"
            
            # Remove non-sentence-ending punctuation from the inputStr
            resultStr = regex.sub(pattern, "", inputStr)
            
            return resultStr, errMsg
        
        else:
            # If no non-sentence-ending punctuation was found, return the original string
            return inputStr, errMsg

    def transferIsNewerThanSynthesis(self):

        # Return True if any transfer output file in the tester folder was written after the synthesis output file. In advanced mode a transfer from the first or second rules tab writes
        # target_text1.txt or target_text2.txt rather than target_text.txt, so all three are checked. Use nanosecond times, because Transfer and Synthesize are often clicked within the same second.
        if not os.path.exists(self.synthesisFilePath):

            return False

        synthesisTime = os.stat(self.synthesisFilePath).st_mtime_ns

        for targetName in [TARGET_FILE, TARGET_FILE1, TARGET_FILE2]:

            targetPath = os.path.join(self.testerFolder, targetName)

            if os.path.exists(targetPath) and os.stat(targetPath).st_mtime_ns > synthesisTime:

                return True

        return False

    def AddTestbedButtonClicked(self):

        self.ui.TestsAddedLabel.setText('')
        activeLexicalUnitsStr = self.getActiveLexicalUnits()

        # If there are no lexical units, warn the user and return
        if not activeLexicalUnitsStr.strip():

            self.ui.SynthTextEdit.setPlainText(self.nothingSelectedMsg)
            return

        # If the user transferred again after the last synthesis, the Synthesized Text box holds the result for the earlier transfer, which may not even be the same sentence.
        # Make sure they really want that result to become the test's expected result.
        if self.transferIsNewerThanSynthesis():

            retVal = QMessageBox.question(self, _translate('LiveRuleTesterTool', 'Add to Testbed'), _translate('LiveRuleTesterTool', "It looks like you didn't synthesize after your last transfer. This could make the test you are adding have wrong expected data. Are you sure you want to add the test?"), QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No)

            if retVal != QMessageBox.StandardButton.Yes:

                return

        # Set the direction attribute
        if self.__sentModel.getRTL():
            direction = RTL
        else:
            direction = LTR

        try:
            fileObj = FlexTransTestbedFile(direction, self.__report)
        except:
            QMessageBox.warning(self, _translate('LiveRuleTesterTool', 'Not Found Error'), _translate('LiveRuleTesterTool', 'Problem with the testbedfile. Check that you have TestbedFile set to a value in your configuration file. Normally it is set to ..\\testbed.xml'))
            return

        testbedObj = fileObj.getFLExTransTestbedXMLObject()

        # Adding the first test creates the testbed, so Edit Testbed can be used now - unless the Temporary Text is showing, which keeps it off (see __init__).
        if fileObj.isNew() and self.temporaryTextOrigin is None:

            self.ui.editTestbedButton.setEnabled(True)


        # Get the current list of tests in the XML testbed
        testXMLObjList = testbedObj.getTestXMLObjectList()

        # Get the synthesis result text
        synResult = self.ui.SynthTextEdit.toPlainText().strip()

        # Remove the RTL marker
        synResult = re.sub('\u200F','', synResult)

        # Remove multiple spaces
        synResult = re.sub(r'\s{2,}', ' ', synResult)

        # Remove non-sentence-ending punctuation
        synResult, errMsg = self.removeNonSentencePunctuation(synResult, self.__sentPunc)

        if errMsg:
            QMessageBox.warning(self, _translate('LiveRuleTesterTool', 'Testbed Error'), errMsg)
            return
        
        cnt = 0

        luObjList = self.getLexUnitObjsFromString(activeLexicalUnitsStr)

        if luObjList == None:
            return

        # take the lexical unit(s) and result and build a Test XML node
        comment_text = self.ui.commentTestField.text()
        myTestXMLObj = self.buildTestNodeFromInput(luObjList, synResult, comment=comment_text)

        # We'll get None if there was an error
        if myTestXMLObj == None:
            return

        # If we created a new testbed, just add the new test
        if fileObj.isNew():
            testbedObj.addToTestbed(myTestXMLObj)
            cnt += 1
        else:
            # Check if the lexical unit already exists for a test in the testbed
            # None gets returned if it wasn't found
            existingTestXMLObj = self.getExistingTest(testXMLObjList, myTestXMLObj)

            if existingTestXMLObj:

                # Get confirmation from the user. Only display Yes and No buttons.
                retVal = self.ShowOverwritePrompt(myTestXMLObj.getLUString(), showAllButtons=False)

                # See if we should overwrite
                if retVal == QMessageBox.StandardButton.Yes:

                    testbedObj.overwriteInTestbed(existingTestXMLObj, myTestXMLObj)
                    cnt += 1
            else:
                testbedObj.addToTestbed(myTestXMLObj)
                cnt += 1

        # Tell the user how many tests were added.
        if cnt == 1:

            feedbackStr = _translate('LiveRuleTesterTool', '{0} test added.').format(str(cnt))
        else:
            feedbackStr = _translate('LiveRuleTesterTool', '{0} tests added.').format(str(cnt))

        self.ui.TestsAddedLabel.setText(feedbackStr)

        # Write the XML file
        if cnt > 0:

            fileObj.write(TAG_BEFORE_TEST_ADDED)

            # Save a copy of every transfer rules file this project has, so there is a record of the rules that produced the result this test now expects. An advanced project's interchunk and
            # postchunk files go too, since the test went through all of those phases. The result is ignored on purpose: failing to save a copy must not undo a test the user has just added, and a
            # message raised here wouldn't be seen until the tester window closes anyway, which would put it a long way from what caused it.
            RuleFileHistory.saveHistoryCopies(ReadConfig.getTransferRuleFiles(self.__configMap, self.__report), RuleFileHistory.TAG_TEST_ADDED)

    def getExistingTest(self, testXMLObjList, myTestXMLObj):

        for testXMLObj in testXMLObjList:
            if testXMLObj.equalLexUnits(myTestXMLObj):
                return testXMLObj

        return None

    def loadTestbed(self):
        pass

    def hasRTLdata(self, word1):
        for i in range(0, len(word1)):
            if unicodedata.bidirectional(word1[i]) in ('R', 'AL'):
                return True
        return False

    def setUpHermitCrab(self):

        # Get the HermitCrab configuration file path and, the first time through, load the HermitCrab synthesis DLL. Returns the configuration file path or None if something went wrong,
        # in which case the user has already been told what happened. The caller is responsible for the wait cursor.
        HCconfigPath = ReadConfig.getConfigVal(self.__configMap, ReadConfig.HERMIT_CRAB_CONFIG_FILE, self.__report)

        if not HCconfigPath:

            QMessageBox.warning(self, _translate('LiveRuleTesterTool', 'Configuration Error'), _translate('LiveRuleTesterTool', 'HermitCrab settings not found.'))
            return None

        useHCsynthDll = True
        if useHCsynthDll and self.HCdllObj is None:

            # Change to the Fieldworks folder for doing the dll operations
            fieldworksDir = os.getenv(ENVIR_VAR_FIELDWORKSDIR)

            if not fieldworksDir:
                QMessageBox.warning(self, _translate("LiveRuleTesterTool", 'Directory Error'), _translate("LiveRuleTesterTool", 'Fieldworks directory is not set.'))
                return None

            try:
                os.chdir(fieldworksDir)

            except OSError as e:
                QMessageBox.warning(self, _translate("LiveRuleTesterTool", 'Directory Error'), _translate("LiveRuleTesterTool", 'Could not change to the Fieldworks directory: {fieldworksDir}. Error: {e}').format(fieldworksDir=Utils.shortenPathForDisplay(fieldworksDir), e=e))
                return None

            # Import the clr module from pythonnet
            import clr

            # Load the DLL
            try:
                clr.AddReference('HCSynthByGlossDll') # type: ignore
                from SIL.HCSynthByGloss import HCSynthByGlossDll # type: ignore
            except:

                # try loading the old version (HCSynthByGloss2) of the DLL for compatibility with older versions of FLExTrans
                # Newer versions of FLEx have this dll installed by FLEx (3.8+), but older versions don't and the dll was installed by FLExTrans (3.14.1 or earlier).
                try:
                    from SIL.HCSynthByGloss2 import HCSynthByGlossDll # type: ignore

                except Exception as e:
                    QMessageBox.warning(self, _translate("LiveRuleTesterTool", 'DLL Error'), _translate("LiveRuleTesterTool", 'An exception occurred. Could not initialize the HermitCrab synthesis DLL. Error: {e}').format(e=e))
                    return None

            # Initialize the object with the output file name
            try:
                self.HCdllObj = HCSynthByGlossDll(self.surfaceFormsFile)

            except Exception as e:

                QMessageBox.warning(self, _translate("LiveRuleTesterTool", 'DLL Error'), _translate("LiveRuleTesterTool", 'An exception occurred. Could not initialize the HermitCrab synthesis DLL. Error: {e}').format(e=e))
                return None

        return HCconfigPath

    def refreshTargetLexicon(self, HCconfigPath, forceRebuild=False):

        # Catalog the target affixes and extract the target lexicon. This is the slow part of synthesizing, so normally we only do it when something needs doing - the first time through or after
        # the user clicks the Refresh Target Lexicon button. That button passes forceRebuild=True so the lexicon gets rebuilt even when the cached files look up to date. Returns False if a fatal
        # error happened, in which case the user has already been told what happened. The caller is responsible for the wait cursor.
        ## CATALOG
        # Catalog all the target affixes
        if self.__doCatalog or forceRebuild:

            try:
                errorList = CatalogTargetAffixes.catalog_affixes(self.__DB, self.__configMap, self.affixGlossPath)
            except:
                QMessageBox.warning(self, _translate('LiveRuleTesterTool', 'Locked DB?'), _translate('LiveRuleTesterTool', 'The project could be locked. Check if sharing is checked for the target project. \
                                    If it is, run the Clean Files module and then the Catalog Target Affixes module and report any errors to the developers.'))
                return False

            # check for fatal errors
            fatal, msg = Utils.checkForFatalError(errorList, None)

            if fatal:
                QMessageBox.warning(self, _translate('LiveRuleTesterTool', 'Catalog Prefix Error'), _translate('LiveRuleTesterTool', '{0}\nRun the {1} module separately for more details.').format(msg, CatalogTargetAffixes.docs[FTM_Name]))
                return False

            # Check for warnings. This should only be duplicate affix warnings.
            warn, msgList = Utils.checkForWarning(errorList, None)

            if warn:
                self.ui.warningTextEdit.setPlainText(msgList)

            self.__doCatalog = False

        ## EXTRACT
        # Extract the target lexicon
        if self.__extractIt or forceRebuild:

            # We have two possible extracts, one for STAMP and one for HermitCrab
            if self.doHermitCrabSynthesisBool:

                # Extract the lexicon, HermitCrab style. (The whole HC configuration file, actually) When the user asked for a refresh, don't settle for the cached configuration file, rebuild it.
                errorList = DoHermitCrabSynthesis.extractHermitCrabConfig(self.__DB, self.__configMap, HCconfigPath, self.__report, useCacheIfAvailable=not forceRebuild, DLLobj=self.HCdllObj)

                # check for fatal errors
                fatal, msg = Utils.checkForFatalError(errorList, None)

                if fatal:
                    errorStr = msg
                    if not self.HCdllObj:
                        errorStr += _translate('LiveRuleTesterTool', '\nRun the {0} module separately for more details.').format(DoHermitCrabSynthesis.docs[FTM_Name])
                    QMessageBox.warning(self, _translate('LiveRuleTesterTool', '{0} Error').format(DoHermitCrabSynthesis.docs[FTM_Name]), errorStr)
                    return False
            else:
                # Extract the lexicon, STAMP style. This one always rebuilds the dictionary files, it never uses the cached ones.
                errorList = DoStampSynthesis.extract_target_lex(self.__DB, self.__configMap)

                # check for fatal errors
                fatal, msg = Utils.checkForFatalError(errorList, None)

                if fatal:
                    QMessageBox.warning(self, _translate('LiveRuleTesterTool', '{0} Error').format(DoStampSynthesis.docs[FTM_Name]), _translate('LiveRuleTesterTool', '{0}\nRun the {1} module separately for more details.').format(msg, DoStampSynthesis.docs[FTM_Name]))
                    return False

            self.__extractIt = False

        return True

    def RefreshTargetLexiconButtonClicked(self):

        self.ui.SynthTextEdit.setPlainText('')
        self.ui.warningTextEdit.setPlainText('')

        # Cataloging and extracting take a while, so put up the hourglass. Process the events so the cursor actually gets painted before we start and disable the button so an impatient user
        # can't kick off a second refresh on top of this one.
        self.setCursor(QtCore.Qt.CursorShape.WaitCursor)
        self.ui.refreshTargetLexiconButton.setEnabled(False)
        QApplication.processEvents()

        try:
            # HermitCrab synthesis needs the configuration file path and the synthesis DLL before we can extract anything.
            HCconfigPath = None

            if self.doHermitCrabSynthesisBool:

                HCconfigPath = self.setUpHermitCrab()

                if not HCconfigPath:
                    return

            # Do the work now instead of setting a flag for the next synthesis to act on. Force the rebuild - the user clicked this button because they want the lexicon rebuilt, not because
            # a date stamp says it's out of date. The next synthesis then skips these steps and goes faster.
            self.refreshTargetLexicon(HCconfigPath, forceRebuild=True)

        finally:
            self.ui.refreshTargetLexiconButton.setEnabled(True)
            self.unsetCursor()

    def SynthesizeButtonClicked(self):
        self.ui.TestsAddedLabel.setText('')
        self.ui.warningTextEdit.setPlainText('')
        errorList = []

        # Check if the target text is empty give a warning
        if not self.ui.TargetTextEdit.toPlainText().strip() or self.ui.TargetTextEdit.toPlainText() == self.nothingSelectedMsg:

            self.ui.SynthTextEdit.setPlainText(_translate('LiveRuleTesterTool', 'There are no target text morphemes. Click the Transfer button first.'))
            return

        # If there are no lexical units, warn the user and return
        if not self.getActiveLexicalUnits().strip():

            self.ui.SynthTextEdit.setPlainText(self.nothingSelectedMsg)
            return        

        self.setCursor(QtCore.Qt.CursorShape.WaitCursor)

        # Make the text box blank to start out.
        self.ui.SynthTextEdit.setPlainText('')

        HCconfigPath = None

        if self.doHermitCrabSynthesisBool:

            HCconfigPath = self.setUpHermitCrab()

            if not HCconfigPath:

                self.unsetCursor()
                return

        ## CATALOG & EXTRACT
        # Catalog the target affixes and extract the target lexicon. Nothing happens here if the Refresh Target Lexicon button already took care of it.
        if self.refreshTargetLexicon(HCconfigPath) == False:

            self.unsetCursor()
            return

        ## CONVERT
        # if the target text has changed, we need to do the affixes and convert the target text to STAMP format
        if self.__convertIt == True:

            # Convert the target text to .ana format (for STAMP)
            errorList = ConvertTextToSTAMPformat.convert_to_STAMP(self.__DB, self.__configMap, self.targetAnaPath, self.affixGlossPath, self.transferResultsPath,
                                                                   self.doHermitCrabSynthesisBool, self.HCmasterFile)
            # check for fatal errors
            fatal, msg = Utils.checkForFatalError(errorList, None)

            if fatal:
                QMessageBox.warning(self, _translate('LiveRuleTesterTool', 'Convert to STAMP Error'), _translate('LiveRuleTesterTool', '{0}\nRun the Convert to {1} module separately for more details.').format(msg, ConvertTextToSTAMPformat.docs[FTM_Name]))
                self.unsetCursor()
                return

            self.__convertIt = False

        ## SYNTHESIZE
        # We have two possible syntheses, one for STAMP and one for HermitCrab
        if self.doHermitCrabSynthesisBool:

            # Check if the user wants to do a trace which will bring up a web page.
            traceIt = self.ui.traceHermitCrabSynthesisCheckBox.isChecked()

            errorList = DoHermitCrabSynthesis.synthesizeWithHermitCrab(self.__configMap, HCconfigPath, self.synthesisFilePath, self.parsesFile, self.HCmasterFile, self.surfaceFormsFile, self.transferResultsPath,\
                                                                       report=None, trace=traceIt, DLLobj=self.HCdllObj, overrideClean=self.ui.DoNotCleanupCheckbox.isChecked())

            # check for fatal errors
            fatal, msg = Utils.checkForFatalError(errorList, None)

            if fatal:
                errorStr = msg
                if not self.HCdllObj:
                    errorStr += _translate('LiveRuleTesterTool', '\nRun the {0} module separately for more details.').format(DoHermitCrabSynthesis.docs[FTM_Name])
                QMessageBox.warning(self, _translate('LiveRuleTesterTool', '{0} Error').format(DoHermitCrabSynthesis.docs[FTM_Name]), errorStr)
                self.unsetCursor()
                return
        else:
            errorList = DoStampSynthesis.synthesize(self.__configMap, self.targetAnaPath, self.synthesisFilePath, report=None, overrideClean=self.ui.DoNotCleanupCheckbox.isChecked(), DB=self.__DB)

            # check for fatal errors
            fatal, msg = Utils.checkForFatalError(errorList, None)

            if fatal:
                QMessageBox.warning(self, _translate('LiveRuleTesterTool', '{moduleName} Error').format(moduleName=DoStampSynthesis.docs[FTM_Name]), 
                     _translate('LiveRuleTesterTool', f'{msg}\n' + 'Run the {moduleName} module separately for more details.').format(moduleName=DoStampSynthesis.docs[FTM_Name]))
                self.unsetCursor()
                return

        # Load the synthesized result into the text box
        with open(self.synthesisFilePath, encoding='utf-8') as synthResultFile:

            synthText = synthResultFile.read()

        # Apply Text Out Rules if desired
        if self.ui.applyTextOutRulesCheckbox.isChecked() and self.textOutElemTree and len(synthText) > 0:

            synthText, errMsg = TextInOutUtils.applySearchReplaceRules(synthText, self.textOutElemTree)

            if synthText is None:

                synthText = errMsg

        # if RTL text, prepend the RTL mark
        if self.hasRTLdata(synthText[:len(synthText)//2]): # just check the 1st half of the string.
            
            synthText = '\u200F' + synthText
            self.ui.SynthTextEdit.setLayoutDirection(QtCore.Qt.LayoutDirection.RightToLeft)
        else:
            self.ui.SynthTextEdit.setLayoutDirection(QtCore.Qt.LayoutDirection.LeftToRight)

        # If we got no output, give a string to the user to indicate it.
        if len(synthText) == 0:
            
            synthText = 'Synthesis produced no output.'

        self.ui.SynthTextEdit.setPlainText(synthText)

        # See if we have synthesis text without @'s. If so, enable the Add to Testbed button
        if len(synthText) > 0 and re.search('@', synthText) == None:

            self.ui.addToTestbedButton.setEnabled(True)

        else:
            self.ui.addToTestbedButton.setEnabled(False)

        self.unsetCursor()
        return

    def UpButtonClicked(self):

        self.moveSelectedRule(-1)

    def DownButtonClicked(self):

        self.moveSelectedRule(1)

    def moveSelectedRule(self, direction):

        # direction is -1 to move the selected rule up, +1 to move it down. Bail unless there is a selection and the models exist.
        if not (self.TRIndex and self.__rulesElement and self.__ruleModel):

            return

        row = self.TRIndex.row()
        targetRow = row + direction

        # Bail if the target row would be off either end of the list.
        if not (0 <= targetRow < len(list(self.__rulesElement))):

            return

        # Get the current list item and move it to the target position.
        elemToMove = self.__rulesElement[row]
        self.__rulesElement.remove(elemToMove)
        self.__rulesElement.insert(targetRow, elemToMove)

        # Swap the check states of the current and target items, but only if both actually exist.
        currItem = self.__ruleModel.item(row)
        targetItem = self.__ruleModel.item(targetRow)

        if currItem and targetItem:

            currState = currItem.checkState()
            targetState = targetItem.checkState()

            currItem.setCheckState(targetState)
            targetItem.setCheckState(currState)

        myIndex = self.__ruleModel.index(targetRow, self.TRIndex.column())
        self.ui.listTransferRules.setCurrentIndex(myIndex)

        # redo the display
        self.rulesListClicked(myIndex)

    def SelectAllCheckBoxClicked(self):
        
        if not self.__ruleModel:
            return
        
        state = self.ui.selectAllCheckBox.checkState()

        if state == QtCore.Qt.CheckState.Checked:

            newState = state

        elif state == QtCore.Qt.CheckState.Unchecked:

            newState = QtCore.Qt.CheckState.Unchecked

        else: #state == QtCore.Qt.CheckState.PartiallyChecked:
            
            newState = QtCore.Qt.CheckState.Checked
            self.ui.selectAllCheckBox.setCheckState(QtCore.Qt.CheckState.Checked)

        if self.lastSelectAllState == QtCore.Qt.CheckState.PartiallyChecked:

            newState = QtCore.Qt.CheckState.Unchecked
            self.ui.selectAllCheckBox.setCheckState(QtCore.Qt.CheckState.Unchecked)

        # Loop through all the items in the rule list model
        for i in range(0, self.__ruleModel.rowCount()):

            # change each box
            myItem = self.__ruleModel.item(i)

            if myItem:
                myItem.setCheckState(newState)

        # Redo the numbering
        self.rulesListClicked(self.TRIndex)

    def RefreshClicked(self):
        self.saveChecked()
        self.loadTransferRules()
        self.ui.SynthTextEdit.setPlainText('')
        self.__ClearStuff()
        self.restoreChecked()

        # Redo the numbering
        self.rulesListClicked(self.TRIndex)

    def collectChecks(self, myList, myModel):

        # Loop through all the items in the rule list model
        for i in range(0, myModel.rowCount()):

            # Store as plain int (1/0) so str() serialises correctly in PyQt6
            if myModel.item(i).checkState() == QtCore.Qt.CheckState.Checked:
                myList.append(1)
            else:
                myList.append(0)

    def collectWordChecks(self, myList, checkBoxList):

        # Loop through all the items in the rule list model
        for i in range(0, len(checkBoxList)):

            # We only need to check the first x that are visible to the user.
            if checkBoxList[i].isVisible() == False:
                break

            # Save the state of each check box
            if checkBoxList[i].checkState() == QtCore.Qt.CheckState.Checked:
                myList.append(1)
            else:
                myList.append(0)

    def saveCheckedWords(self):

        self.wordsCheckedList.clear()

        self.collectWordChecks(self.wordsCheckedList, self.__checkBoxList)

    def saveChecked(self):

        self.rulesCheckedList.clear()

        self.collectChecks(self.rulesCheckedList, self.__transferModel)

        if self.advancedTransfer:

            self.interChunkRulesCheckedList.clear()
            self.collectChecks(self.interChunkRulesCheckedList, self.__interChunkModel)

            self.postChunkRulesCheckedList.clear()
            self.collectChecks(self.postChunkRulesCheckedList, self.__postChunkModel)

    def recheck(self, myList, myModel):

        # Loop through all the items in the rule list model
        for i in range(0, myModel.rowCount()):

            if i < len(myList):

                # Set the state of each check box
                myModel.item(i).setCheckState(QtCore.Qt.CheckState.Checked if myList[i] == 1 else QtCore.Qt.CheckState.Unchecked)

    def recheckWords(self, myList, checkBoxList):

        # Loop through all the items in the rule list model
        for i in range(0, len(checkBoxList)):

            if i < len(myList):

                # Set the state of each check box
                checkBoxList[i].setCheckState(QtCore.Qt.CheckState.Checked if myList[i] == 1 else QtCore.Qt.CheckState.Unchecked)
            else:
                break

    def restoreCheckedWords(self):

        self.recheckWords(self.wordsCheckedList, self.__checkBoxList)
        self.SourceCheckBoxClicked()

    def restoreChecked(self):

        self.recheck(self.rulesCheckedList, self.__transferModel)

        if self.advancedTransfer:

            self.recheck(self.interChunkRulesCheckedList, self.__interChunkModel)
            self.recheck(self.postChunkRulesCheckedList, self.__postChunkModel)

    def doLexicalUnitProcessing(self, mySent, i, paragraph_element):
        # Split compounds
        # The 2nd part of the tuple has the data stream info.
        luStr = Utils.split_compounds(mySent[i][1])

        # parse the lexical units. This will give us tokens before, between
        # and after each lu. E.g. ^hi1.1<n>$, ^there2.3<dem><pl>$ gives
        #                         ['', 'hi1.1<n>', ', ', 'there2.3<dem><pl>', '']
        # in this case we won't have punctuation
        tokens = re.split(r'\^|\$', luStr)

        # process pairs of tokens (white space and lexical unit)
        # we only care about the 2nd item in the pair, the lexical unit
        for j in range(0, len(tokens)-1,2):

            # Save the lexical unit in the saved string

            # if we have <sent> remove the space currently at the end of lexicalUnits
            if re.search(SENT_TAG, tokens[j+1]):
                self.__lexicalUnits = self.__lexicalUnits[:-1]

            # Preserve whitespace that may be between compound elements by adding the j+2 item
            self.__lexicalUnits += '^' + tokens[j+1] + '$' + tokens[j+2]

            # Turn the lexical unit into color-coded html.
            processLexicalUnit(tokens[j+1]+' ', paragraph_element, self.__sentModel.getRTL(), True) # last parameter: show UNK categories

        # Add a space at the end
        self.__lexicalUnits += ' '

    def SourceCheckBoxClicked(self):

        # The selected words changed, so any transfer and synthesis results showing are for the old selection.
        self.__ClearStuff()

        mySent = self.__sentModel.getSent(self.lastSentNum)
        self.__lexicalUnits = ''

        # Create a <p> html element
        paragraph_element = ET.Element('p')

        # Loop through all the check boxes
        for i in range(0, len(mySent)):

            # If the check box is checked, put the data stream form into the source box
            if self.__checkBoxList[i].isChecked():

                # process this lexical unit to set both the lexicalUnits variable
                # and get an color-coded html element (<p>)
                self.doLexicalUnitProcessing(mySent, i, paragraph_element)

        # The paragraph_element now has one or more <span> children, turn it into a string
        val = ET.tostring(paragraph_element, encoding='unicode')

        # The text box will turn the html into rich text
        self.ui.SelectedWordsEdit.setText(val)

        # Put the same thing into the manual edit, but in data stream format.
        self.ui.ManualEdit.setPlainText(self.__lexicalUnits)

    def listSentClicked(self):

        # The selected sentence changed, so any results showing are for the old sentence. Left there, Add to Testbed could pair this sentence with the old sentence's synthesis result.
        self.__ClearStuff()

        self.lastSentNum = self.ui.listSentences.currentIndex().row()
        mySent = self.__sentModel.getSent(self.lastSentNum)
        self.__lexicalUnits = ''

        # Create a <p> html element
        paragraph_element = ET.Element('p')

        for i in range(0, len(mySent)):

            # process this lexical unit to set both the lexicalUnits variable
            # and get an color-coded html element (<p>)
            self.doLexicalUnitProcessing(mySent, i, paragraph_element)

        # The paragraph_element now has one or more <span> children, turn them into a string
        val = ET.tostring(paragraph_element, encoding='unicode')

        # The text box will turn the html into rich text
        self.ui.SelectedSentencesEdit.setText(val)

        # Put the same thing into the manual edit, but in data stream format.
        self.ui.ManualEdit.setPlainText(self.__lexicalUnits)

    def selectTestWords(self, sentNum, wordIndexes):

        # Start on a test the user sent here from the Testbed Log Viewer or the Testbed Editor (see STARTING FROM A TEST): check the test's words in their sentence on the Select Words tab,
        # just as if the user had picked them there. RunModule calls this once the window is built, so what it selects replaces the sentence and words restored from window.settings.txt.

        # In advanced transfer the interchunk and postchunk tabs take their source from the transfer phase's output, so go back to the transfer tab, where the source words are chosen.
        if self.ui.tabRules.currentIndex() != 0:

            self.ui.tabRules.setCurrentIndex(0)

        # Changing to the Select Words tab builds the check boxes for the last sentence (sourceTabClicked), and changing the sentence builds them for the new one (listSentComboClicked).
        # Those signals only fire on a change, so when the test's sentence is already the current one, build its check boxes outright.
        self.ui.tabSource.setCurrentIndex(0)

        if self.ui.SentCombo.currentIndex() == sentNum:

            self.listSentComboClicked()
        else:
            self.ui.SentCombo.setCurrentIndex(sentNum)

        # Check just the test's words. restoreCheckedWords also fills in the source box and the lexical units that Transfer will use.
        self.wordsCheckedList = [1 if i in wordIndexes else 0 for i in range(len(self.__sentModel.getSent(sentNum)))]
        self.restoreCheckedWords()

    def getActiveLexicalUnits(self):
        if self.ui.tabSource.currentIndex() == 0:
            ret = self.__lexicalUnits
        elif self.ui.tabSource.currentIndex() == 1:
            ret = self.__lexicalUnits
        else:
            ret = (self.ui.ManualEdit.toPlainText())
        return ret
    def getActiveSrcTextEditVal(self):
        if self.ui.tabSource.currentIndex() == 0:
            ret = self.ui.SelectedWordsEdit.toHtml()
        elif self.ui.tabSource.currentIndex() == 1:
            ret = self.ui.SelectedSentencesEdit.toHtml()
        else:
            ret = self.ui.ManualEdit.toPlainText()
        return ret
    def __ClearAllChecks(self):

        for check in self.__checkBoxList:
            check.setVisible(False)
            check.setChecked(False)

    # set global variables to the appropriate list variables
    # change interface as needed.
    def __MakeVisible(self, isVisible):

        # hide or unhide the sentence drop-down box, list box, check box area
        self.ui.SentCombo.setVisible(isVisible)
        self.ui.scrollArea.setVisible(isVisible)
        self.ui.listSentences.setVisible(isVisible)

    # Clear the result areas. Called whenever the results showing no longer belong to what is selected - a different sentence or words, reloaded rules, a different rules tab, etc.
    def __ClearStuff(self):

        self.ui.TestsAddedLabel.setText('')
        self.ui.TargetTextEdit.setPlainText('')
        self.ui.LogEdit.setText('')
        self.ui.SynthTextEdit.setPlainText('')
        self.ui.warningTextEdit.setPlainText('')

        # There's no synthesis result now, so there is nothing to add to the testbed until the user synthesizes again. Otherwise a stale result could be paired with the new selection.
        self.ui.addToTestbedButton.setEnabled(False)

    # The user typed in the manual entry box, so the lexical units changed and the results showing are for the old ones. The other selection functions also set this box's text, but they
    # clear the results themselves, so only react when the manual entry tab is the one showing.
    def ManualEditChanged(self):

        if self.ui.tabSource.currentIndex() == 2: # manual entry

            self.__ClearStuff()

    # Move keyboard focus to the active source-selection widget. Called when the tool opens (including when it restarts after the user picks a different source text) so the arrow keys work right away.
    # Without this the source text combo box keeps the focus, so an arrow key press changes the source text again instead of navigating the selection. See issue #1134.
    def setFocusToActiveSourceTab(self):

        if self.ui.tabSource.currentIndex() == 0: # check boxes with words

            self.ui.SentCombo.setFocus()

        elif self.ui.tabSource.currentIndex() == 1: # sentence list

            self.ui.listSentences.setFocus()

        else: # manual entry

            self.ui.ManualEdit.setFocus()

    def sourceTabClicked(self):

        if self.ui.tabSource.currentIndex() == 0: # check boxes

            # if no selection (-1), don't set the current index
            if self.lastSentNum != -1:

                self.ui.SentCombo.setCurrentIndex(self.lastSentNum)
                self.ui.SentCombo.update()
                self.listSentComboClicked()

            # self.ui.selectWordsHintLabel.setVisible(True)

        elif self.ui.tabSource.currentIndex() == 1: # sentence list

            # if no selection (-1), don't set the current index
            if self.lastSentNum != -1:

                qIndex = self.__sentModel.createIndex(self.lastSentNum, 0)
                self.ui.listSentences.setCurrentIndex(qIndex)
                self.listSentClicked()

            # self.ui.selectWordsHintLabel.setVisible(False)

        else: # manual entry
            pass
            # self.ui.selectWordsHintLabel.setVisible(False)

    def rulesTabClicked(self):

        if self.advancedTransfer:
            if self.ui.tabRules.currentIndex() == 0: # 'tab_transfer_rules':
                self.__ruleModel = self.__transferModel
                self.__rulesElement = self.__transferRulesElement

                # unhide stuff
                self.__MakeVisible(True)

                # re-write the check boxes
                self.SourceCheckBoxClicked()

                if self.ui.tabSource.currentIndex() == 0: # checkboxes with words
                    self.ui.SelectedWordsEdit.setText(self.__tranferPrevSourceHtml)
                elif self.ui.tabSource.currentIndex() == 1: # sentences
                    self.ui.SelectedSentencesEdit.setText(self.__tranferPrevSourceHtml)

                self.__lexicalUnits = self.__tranferPrevSourceLUs

                self.ui.ManualEdit.setPlainText(self.__tranferPrevSourceLUs)

            elif self.ui.tabRules.currentIndex() == 1: #'tab_interchunk_rules':
                self.__ruleModel = self.__interChunkModel
                self.__rulesElement = self.__interchunkRulesElement

                # hide stuff
                self.__MakeVisible(False)

                if self.__prevTab == 0: # transfer
                    self.ui.SelectedWordsEdit.setText(self.__transferHtmlResult)
                    self.ui.SelectedSentencesEdit.setText(self.__transferHtmlResult)
                    self.ui.ManualEdit.setPlainText(self.__transferLexicalUnitsResult)
                    self.__lexicalUnits = self.__transferLexicalUnitsResult
                elif self.__prevTab == 2: # postchunk
                    self.ui.SelectedWordsEdit.setText(self.__interchunkPrevSource)
                    self.ui.SelectedSentencesEdit.setText(self.__interchunkPrevSource)
                    self.ui.ManualEdit.setPlainText(self.__interchunkPrevSourceLUs)
                    self.__lexicalUnits = self.__interchunkPrevSourceLUs

            else: # postchunk
                self.__ruleModel = self.__postChunkModel
                self.__rulesElement = self.__postchunkRulesElement

                # hide stuff
                self.__MakeVisible(False)

                self.ui.SelectedWordsEdit.setText(self.__interchunkHtmlResult)
                self.ui.SelectedSentencesEdit.setText(self.__interchunkHtmlResult)
                self.ui.ManualEdit.setPlainText(self.__interchunkLexicalUnitsResult)
                self.__lexicalUnits = self.__interchunkLexicalUnitsResult

            # After switching tabs, redo the rule numbering display and clear the result areas.
            self.rulesListClicked(self.TRIndex)
            self.__ClearStuff()

            self.__prevTab = self.ui.tabRules.currentIndex()

    def listSentComboClicked(self):

        self.lastSentNum = self.ui.SentCombo.currentIndex()
        mySent = self.__sentModel.getSent(self.lastSentNum)

        # Clear stuff, including the results, which are for the old sentence.
        self.__ClearStuff()
        self.ui.SelectedWordsEdit.setPlainText('')
        self.__ClearAllChecks()
        self.__lexicalUnits = ''
        self.ui.ManualEdit.setPlainText('')

        if self.__sentModel.getRTL():

            self.ui.scrollArea.setLayoutDirection(QtCore.Qt.LayoutDirection.RightToLeft)

        # Remove all widgets from self.contentWidget
        layout = self.contentWidget.layout
        while layout.count(): # type: ignore
            item = layout.takeAt(0) # type: ignore
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)  # Detach from parent (removes from UI)

        # Position a check box for each "word" in the sentence
        for i, wrdTup in enumerate(mySent):

            # Bail out if we have more words than available check boxes
            if i >= len(self.__checkBoxList):
                break

            # Get the ith checkbox
            myCheck = self.__checkBoxList[i]

            # Add widget to the content widget of the scroll area
            self.contentWidget.layout.addWidget(myCheck) # type: ignore
            myCheck.show()

            # Set the text of the check box from the first tuple element. This will be the surface form.
            myCheck.setText(wrdTup[0])

            # If this word has a target(s) in the bilingual lexicon, show as a tooltip
            srcTrgPairsList = self.getTargetsInBilingMap(wrdTup)

            if srcTrgPairsList:

                tipText = self.formatTextForToolTip(srcTrgPairsList)
            else:
                tipText = '---'

            self.__checkBoxList[i].setToolTip(tipText)

    def getTargetsInBilingMap(self, wrdTup):

        dataStreamStr = wrdTup[1].strip() # of the form (\\v 1) ^word1.2<v><3sg>$

        # Find the lexical unit. There should only be one, but there might be non-lexical unit stuff like format markers
        aper_toks = re.split(r'\^|\$', dataStreamStr)

        # one of the tokens will have the lexical unit
        for aper_tok in aper_toks:

            # A valid lexical unit will have <x> in it
            if re.search('<.+>', aper_tok):

                # Split off the lemma part, it's the first token
                toks = re.split(r'<', aper_tok)
                lemma = toks[0]

                if lemma in self.__bilingMap:

                    return self.__bilingMap[lemma]

                # try lowercasing the first letter if we don't find it at first
                else:
                    lowerLemma = firstLower(lemma)

                    if lowerLemma in self.__bilingMap:

                        return self.__bilingMap[lowerLemma]

                # If we found <>, stop looking
                break

        return None

    def formatTextForToolTip(self, srcTrgtPairsList):

        tipStr = ''
        isRtl = self.__sentModel.getRTL()

        # Between the source and target we want an arrow, choose left or right arrows depending on the text direction
        if isRtl:

            arrowStr = '⭠'
        else:
            arrowStr = '⭢'

        # Go through all pairs and add them to the tool tip
        for source, target in srcTrgtPairsList:

            # Combine source and target into one paragraph html string
            tipStr += convertXMLEntryToColoredString(source, isRtl)[:-4] # remove </p> at end
            tipStr += f'&nbsp;{arrowStr}&nbsp;'

            # If the target is mapped to nothing (which happens if the user chose **None** in the linker),
            # set the right side of the tooltip to **None**
            if target.text is None:

                # If we have RTL orientation, prepend the RTL marker character
                if isRtl:
                    tipStr += '\u200F' + Utils.NONE_HEADWORD
                else:
                    tipStr += Utils.NONE_HEADWORD
            else:
                tipStr += convertXMLEntryToColoredString(target, isRtl)[3:] # remove <p> at beginning

        return tipStr.strip()

    def closeEvent(self, event):

        rulesTab = self.ui.tabRules.currentIndex()
        sourceTab = self.ui.tabSource.currentIndex()

        # Save which rules and which words were checked (this populates self.rulesCheckedList and self.wordsCheckedList).
        self.saveChecked()
        self.saveCheckedWords()

        # Get the font sizes of the source and target widgets.
        sourceFontSize = self.ui.SelectedSentencesEdit.font().pointSizeF()
        targetFontSize = self.ui.SynthTextEdit.font().pointSizeF()

        # Capture the splitter's live panel sizes for the mode showing now (drag/resize handlers keep the other mode's set current), so the latest arrangement is the one written out.
        if getattr(self, 'vSplitter', None) is not None:

            self.recordCurrentSplitterSizes()

        # Collect everything worth remembering into a plain dict, then write it out as a self-describing TOML settings file.
        settings = {
            'rulesTab': rulesTab,
            'sourceTab': sourceTab,
            'lastSentNum': self.lastSentNum,
            'sourceText': self.__sourceText or '',
            'rulesChecked': self.rulesCheckedList,
            'wordsChecked': self.wordsCheckedList,
            'sourceFontSize': sourceFontSize,
            'targetFontSize': targetFontSize,
            'applyTextOutRules': self.ui.applyTextOutRulesCheckbox.isChecked(),
            'doNotCleanup': self.ui.DoNotCleanupCheckbox.isChecked(),
            'advancedOptions': self.ui.advancedOptionsCheckbox.isChecked(),
            'standardModeDimensions': [self.standardModeDimensions[0], self.standardModeDimensions[1]],
            'advancedModeDimensions': [self.advancedModeDimensions[0], self.advancedModeDimensions[1]],
            'standardModeSplitterSizes': self.standardModeSplitterSizes,
            'advancedModeSplitterSizes': self.advancedModeSplitterSizes,
        }

        # While the Temporary Text shows, keep the real text's saved choices rather than the temporary sentence's (see __init__).
        if self.temporaryTextOrigin is not None:

            settings.update(self.realTextSettings)

        # Import tomli_w lazily so this module can still be imported when the package isn't installed (e.g. CI unit tests).
        import tomli_w

        with open(self.windowsSettingsFile, 'wb') as settingsFile:

            tomli_w.dump(settings, settingsFile)

        if self.HCdllObj:

            # Return back to the directory we were in orginally before doing the dll operations
            os.chdir(os.path.dirname(FTPaths.CONFIG_PATH))

    def removeSampleLogicRule(self, rulesElement):

        for rule in rulesElement:

            if re.search(SAMPLE_LOGIC, rule.attrib['comment']):

                rulesElement.remove(rule)
                break

    def loadTransferRules(self):

        # Escape some characters and write as NFD unicode.
        if RunApertium.stripRulesFile(self.__report, self.testerFolder, self.__transfer_rules_file, RULE_FILE1) == True:

            return True
        
        test_tree = ET.parse(str(self.__transfer_rules_file))
        test_rt = test_tree.getroot()
        self.__transferRulesElement = test_rt.find('section-rules')

        if self.__transferRulesElement is not None:

            # Remove the Sample logic rule if present
            self.removeSampleLogicRule(self.__transferRulesElement)

            self.__transferRuleFileXMLtree = test_tree
            self.__transferModel = QStandardItemModel ()
            self.displayRules(self.__transferRulesElement, self.__transferModel)

            # Initialize the model for the rule list control
            self.ui.listTransferRules.setModel(self.__transferModel)
            self.ui.listTransferRules.setItemDelegate(CheckboxDelegate(self.ui.listTransferRules))
            self.__transferModel.dataChanged.connect(lambda *_: self.rulesListClicked())

            # Keep TRIndex (the row the up/down arrows act on) in sync with the selected/highlighted row.
            transferSelectionModel = self.ui.listTransferRules.selectionModel()

            if transferSelectionModel:

                transferSelectionModel.currentChanged.connect(lambda current, previous: self.rulesListClicked(current) if current.isValid() else None)

        else:
            QMessageBox.warning(self, _translate('LiveRuleTesterTool', 'Invalid Rules File'), \
            _translate('LiveRuleTesterTool', 'The transfer file has no transfer element or no section-rules element'))
            return False

        # Check if the interchunk file exists. If it does, we assume we have advanced transfer going on
        interchunk_rules_file = ReadConfig.getConfigVal(self.__configMap, ReadConfig.TRANSFER_RULES_FILE2, self.__report, giveError=False)

        if interchunk_rules_file and os.path.isfile(interchunk_rules_file):

            # Escape some characters and write as NFD unicode.
            if RunApertium.stripRulesFile(self.__report, self.testerFolder, interchunk_rules_file, RULE_FILE2) == True:

                return True

            interchunk_tree = ET.parse(interchunk_rules_file)
            interchunk_rt = interchunk_tree.getroot()
            self.__interchunkRulesElement = interchunk_rt.find('section-rules')

            if self.__interchunkRulesElement is not None:

                self.__interChunkRuleFileXMLtree = interchunk_tree
                self.__interChunkModel = QStandardItemModel()
                self.displayRules(self.__interchunkRulesElement, self.__interChunkModel)
                # Initialize the model for the rule list control
                self.ui.listInterChunkRules.setModel(self.__interChunkModel)
                self.ui.listInterChunkRules.setItemDelegate(CheckboxDelegate(self.ui.listInterChunkRules))
                self.__interChunkModel.dataChanged.connect(lambda *_: self.rulesListClicked())

                # Keep TRIndex (the row the up/down arrows act on) in sync with the selected/highlighted row.
                interChunkSelectionModel = self.ui.listInterChunkRules.selectionModel()

                if interChunkSelectionModel:

                    interChunkSelectionModel.currentChanged.connect(lambda current, previous: self.rulesListClicked(current) if current.isValid() else None)
            else:
                QMessageBox.warning(self, _translate('LiveRuleTesterTool', 'Invalid Interchunk Rules File'), \
                _translate('LiveRuleTesterTool', 'The interchunk transfer file has no transfer element or no section-rules element'))
                return False

            postchunk_rules_file = ReadConfig.getConfigVal(self.__configMap, ReadConfig.TRANSFER_RULES_FILE3, self.__report, giveError=False)

            # Check if the file exists. If it does, we assume we have advanced transfer going on
            if postchunk_rules_file and os.path.isfile(postchunk_rules_file):

                # Escape some characters and write as NFD unicode.
                if RunApertium.stripRulesFile(self.__report, self.testerFolder, postchunk_rules_file, RULE_FILE3) == True:
                    return True

                postchunk_tree = ET.parse(postchunk_rules_file)
                postchunk_rt = postchunk_tree.getroot()
                self.__postchunkRulesElement = postchunk_rt.find('section-rules')

                if self.__postchunkRulesElement is not None:

                    self.__postChunkRuleFileXMLtree = postchunk_tree
                    self.__postChunkModel = QStandardItemModel()
                    self.displayRules(self.__postchunkRulesElement, self.__postChunkModel)
                    # Initialize the model for the rule list control
                    self.ui.listPostChunkRules.setModel(self.__postChunkModel)
                    self.ui.listPostChunkRules.setItemDelegate(CheckboxDelegate(self.ui.listPostChunkRules))
                    self.__postChunkModel.dataChanged.connect(lambda *_: self.rulesListClicked())

                    # Keep TRIndex (the row the up/down arrows act on) in sync with the selected/highlighted row.
                    postChunkSelectionModel = self.ui.listPostChunkRules.selectionModel()

                    if postChunkSelectionModel:

                        postChunkSelectionModel.currentChanged.connect(lambda current, previous: self.rulesListClicked(current) if current.isValid() else None)
                else:
                    QMessageBox.warning(self, _translate('LiveRuleTesterTool', 'Invalid postchunk Rules File'), \
                    _translate('LiveRuleTesterTool', 'The postchunk transfer file has no transfer element or no section-rules element'))
                    return False

                # if we have interchunk and postchunk transfer rules files we are in advanced mode
                self.advancedTransfer = True

        if self.advancedTransfer:

            if self.ui.tabRules.currentIndex() == 0: # 'tab_transfer_rules':

                # Set these global variables to the transfer ones
                self.__ruleModel = self.__transferModel
                self.__rulesElement = self.__transferRulesElement

            elif self.ui.tabRules.currentIndex() == 1: # 'tab_interchunk_rules':

                # Set these global variables to the interchunk ones
                self.__ruleModel = self.__interChunkModel
                self.__rulesElement = self.__interchunkRulesElement

            else: # postchunk

                # Set these global variables to the postchunk ones
                self.__ruleModel = self.__postChunkModel
                self.__rulesElement = self.__postchunkRulesElement

        else:
            # Set these global variables to the transfer ones
            self.__ruleModel = self.__transferModel
            self.__rulesElement = self.__transferRulesElement


        return True

    def rulesListClicked(self, index=None):

        # Guard against re-entrant calls (dataChanged fires during setText/setCheckState)
        if getattr(self, '_rulesListUpdating', False):
            return
        self._rulesListUpdating = True

        try:
            if index is not None and hasattr(index, 'row'):
                self.TRIndex = index

            assert self.__rulesElement is not None

            active_rules = 1
            oneBoxChecked = False
            oneBoxUnchecked = False

            self.rulesChanged = True

            for i, el in enumerate(self.__rulesElement):
                ruleText = el.get('comment')

                if ruleText is None:
                    ruleText = _translate('LiveRuleTesterTool', 'missing comment')

                # Read state BEFORE setText, which can reset it in some Qt6 builds
                item = self.__ruleModel.item(i) if self.__ruleModel else None

                if item is None:
                    continue

                itemState = item.checkState()

                if itemState == QtCore.Qt.CheckState.Checked:

                    oneBoxChecked = True
                    item.setText(ruleText + _translate('LiveRuleTesterTool', ' - Active Rule ') + str(active_rules))
                    item.setCheckState(itemState)  # restore after setText
                    active_rules += 1
                else:
                    oneBoxUnchecked = True
                    item.setText(ruleText)
                    item.setCheckState(itemState)  # restore after setText

            # Update the select-all checkbox to reflect current state
            if oneBoxChecked and oneBoxUnchecked:

                self.ui.selectAllCheckBox.setCheckState(QtCore.Qt.CheckState.PartiallyChecked)
                self.lastSelectAllState = QtCore.Qt.CheckState.PartiallyChecked

            elif oneBoxChecked:

                self.ui.selectAllCheckBox.setCheckState(QtCore.Qt.CheckState.Checked)
                self.lastSelectAllState = QtCore.Qt.CheckState.Checked
            else:
                self.ui.selectAllCheckBox.setCheckState(QtCore.Qt.CheckState.Unchecked)
                self.lastSelectAllState = QtCore.Qt.CheckState.Unchecked

        finally:
            self._rulesListUpdating = False

    def displayRules(self, rulesElement, ruleModel):

        if rulesElement is None:
            return

        # Loop through each rule
        for ruleEl in rulesElement:

            # Get the comment for the rule
            comment = ruleEl.get('comment')

            if comment == None:
                comment = _translate('LiveRuleTesterTool', 'missing comment')

            # Create an item object
            item = QStandardItem(comment)
            item.setCheckable(True)
            item.setCheckState(QtCore.Qt.CheckState.Unchecked)
            ruleModel.appendRow(item)

    def escapeDataStreamsLemmas(self, inputString):

        # Define the substitution function
        def escapeMatch(match):

            initialCaret = match.group(1)
            toEscape = match.group(2)
            escaped = Utils.escapeReservedApertChars(toEscape)
            return initialCaret + escaped + match.group(3)

        # Perform the substitution using the compiled pattern. The pattern looks like this: r'(\^)(.*?)(?<!\\)(<)'
        escapedString = Utils.reBetweenCaretAndFirstAngleBracket.sub(escapeMatch, inputString)

        return escapedString

    def TransferClicked(self):

        self.ui.warningTextEdit.setPlainText('')
        self.setCursor(QtCore.Qt.CursorShape.WaitCursor)

        if self.ui.tabRules.currentIndex() == 0: # 'tab_transfer_rules'
            self.__interchunkHtmlResult = ''
            self.__interchunkLexicalUnitsResult = ''

        self.__convertIt = True

        # Pick the source/rule/target/log file names and the rule-file XML tree for the current mode. In advanced mode each rules tab (transfer/interchunk/postchunk) 
        # chains off the previous tab's output; in standard mode there is just the transfer set, but its target is the final TARGET_FILE rather than TARGET_FILE1.
        tabIndex = self.ui.tabRules.currentIndex()

        if not self.advancedTransfer:

            sourceName, ruleName, targetName, logName, ruleFileTree = SOURCE_APERT, RULE_FILE1, TARGET_FILE, LOG_FILE, self.__transferRuleFileXMLtree

        elif tabIndex == 0: # transfer

            sourceName, ruleName, targetName, logName, ruleFileTree = SOURCE_APERT, RULE_FILE1, TARGET_FILE1, LOG_FILE, self.__transferRuleFileXMLtree

        elif tabIndex == 1: # interchunk

            sourceName, ruleName, targetName, logName, ruleFileTree = TARGET_FILE1, RULE_FILE2, TARGET_FILE2, LOG_FILE2, self.__interChunkRuleFileXMLtree

        else: # postchunk

            sourceName, ruleName, targetName, logName, ruleFileTree = TARGET_FILE2, RULE_FILE3, TARGET_FILE, LOG_FILE3, self.__postChunkRuleFileXMLtree

        sourceFile = os.path.join(self.testerFolder, sourceName)
        trFile = os.path.join(self.testerFolder, ruleName)
        tgtFile = os.path.join(self.testerFolder, targetName)
        logFile = os.path.join(self.testerFolder, logName)

        # Copy the xml structure to a new object
        myTree = copy.deepcopy(ruleFileTree)
        ruleFileRoot = ruleFileTree.getroot()

        # Get the source text data stream to save to the tester folder
        myStr = self.getActiveLexicalUnits()

        if len(myStr) < 1:

            self.ui.TargetTextEdit.setPlainText(self.nothingSelectedMsg)
            self.unsetCursor()
            return

        # Break into punctuation and LUs
        tokens = re.split(r'\^(.+?)\$', myStr)
        myStr = ""

        # Loop through just the lexical units. We will ignore writing punctuation (stuff between LUs). Sentence punctuation is still put out.
        for tok in tokens[1::2]:

            if re.search(SENT_TAG, tok):

                myStr += f'^{tok}$'
            else:
                myStr += f' ^{tok}$'

        # When writing to the source text file, insert slashes before reserved Apertium characters
        with open(sourceFile, 'w', encoding='utf-8') as sourceStreamFile:

            sourceStreamFile.write(self.escapeDataStreamsLemmas(myStr.strip()))

        # Only rewrite the transfer rules file if there was a change
        if self.rulesChanged or self.fixBilingLex:

            # Copy the xml structure to a new object
            myRoot = myTree.getroot()

            srElement = myRoot.find('section-rules')
            if srElement is None:
                return
            
            # Remove the section-rules element
            myRoot.remove(srElement)

            # Recreate the section-rules element
            newSrElement = ET.SubElement(myRoot, 'section-rules')

            rulesElement = ruleFileRoot.find('section-rules')
            if rulesElement is None:
                return

            # Loop through all the selected rules
            for i, ruleEl in enumerate(rulesElement):

                # Add to the xml structure if it is a selected rule
                item = self.__ruleModel.item(i) if self.__ruleModel else None

                if item is None:

                    continue

                if item.checkState() == QtCore.Qt.CheckState.Checked:
                    newSrElement.append(ruleEl)

            # If no rules were selected, create a dummy rule
            if len(list(newSrElement)) < 1:

                # Create a dummy rule that does nothing
                ruleElement = ET.SubElement(newSrElement, 'rule')
                patternElement = ET.SubElement(ruleElement, 'pattern')
                patternItemElement = ET.SubElement(patternElement, 'pattern-item')
                patternItemElement.attrib['n'] = 'c_dummy'
                ET.SubElement(ruleElement, 'action')

                # Create a dummy category to go with the rule
                sectionDefCatsElement = myRoot.find('section-def-cats')

                if sectionDefCatsElement is not None:

                    defCatElement = ET.SubElement(sectionDefCatsElement, 'def-cat')
                    defCatElement.attrib['n'] = 'c_dummy'
                    catItemElement = ET.SubElement(defCatElement, 'cat-item')
                    catItemElement.attrib['tags'] = 'dummy'

            # Indent one element per line before writing, the same way stripRulesFile() in RunApertium does for tr.t1x and for the same reason: without it the whole rules file goes out on a single
            # line, and every line number apertium hands back then says "line 1" and points nowhere - both the trace's "Applied rule 18 line 1" and a compile error's "Error at line N, column N"
            # that now gets shown in the target box. A tab per level is what XMLmind writes and what the shipped rules files use. Indenting only adds whitespace between elements, which
            # apertium-preprocess-transfer ignores, and ET.indent only ever writes into text and tails that are already empty or whitespace, so nothing a rule depends on can be disturbed.
            ET.indent(myTree, space='\t')

            # Write out the file
            myTree.write(trFile, encoding='UTF-8', xml_declaration=True)

            # Convert the file to be decomposed unicode
            Utils.decompose(trFile)

        if self.fixBilingLex:

            # Fix problem characters in symbols of the bilingual lexicon (making a backup copy of the original file)
            subPairs = RunApertium.fixProblemChars(os.path.join(self.testerFolder, BILING_FILE_IN_TESTER_FOLDER))

            # Substitute symbols with problem characters with fixed ones in the transfer file
            RunApertium.subProbSymbols('.', trFile, subPairs)

            self.fixBilingLex = False

        ## Display the results

        # Clear the results box
        self.ui.TargetTextEdit.setText('')

        # Check if attributes are well-formed. Warnings will be reported in the function
        if not self.advancedTransfer:

            errorList = RunApertium.checkRuleAttributesXML(ruleFileRoot)

            for i, triplet in enumerate(errorList):

                if i == 0:

                    self.ui.warningTextEdit.setPlainText(triplet[0])
                else:
                    self.ui.warningTextEdit.setPlainText(self.ui.warningTextEdit.toPlainText()+'\n'+triplet[0])

        # Run the makefile to run Apertium tools to do the transfer component of FLExTrans. Pass in the folder of the bash file to run. The current directory is FlexTools
        ret = RunApertium.run_makefile(self.testerFolder, self.__report)

        if ret:
            apertErrStr = _translate("RunApertium", 'An error happened when running the Apertium tools. The contents of apertium_error.txt is:')

            # make redirects its standard error into this file in whichever folder it was run in, which for the tester is the LiveRuleTester folder and not the Build folder itself. Reading it from
            # the Build folder gave the user the heading above with nothing under it, or worse, a stale error left there by an earlier run of the Run Apertium module.
            apertErrPath = os.path.join(self.testerFolder, RunApertium.APERTIUM_ERROR_FILE)

            try:
                # errors='replace' because make and the Apertium tools write their messages in the console codepage, which isn't always valid utf-8. A decoding error here would have thrown away the
                # whole message, which is exactly the thing this code exists to show, so a few replacement characters in it are much the lesser evil.
                with open(apertErrPath, encoding='utf-8', errors='replace') as apertErrFile:

                    # splitlines() rather than readlines() so that the newlines still on the ends of the lines don't come back doubled when the lines are joined below.
                    lines = apertErrFile.read().splitlines()

            except OSError:

                lines = []

            # An unreadable or empty error file would leave the user with a bare heading and no idea what went wrong, so at least say which file we looked in. This message and the heading above it
            # are both in the RunApertium context, which the tester loads, so the two of them are translated once in RunApertium's .ts rather than a second time here.
            if not [line for line in lines if line.strip()]:

                lines = [_translate("RunApertium", '(no contents could be read from {file})').format(file=Utils.shortenPathForDisplay(apertErrPath))]

            apertErrStr = '\n'.join([apertErrStr] + lines)

            self.ui.TargetTextEdit.setPlainText(apertErrStr)
            self.unsetCursor()
            return

        # Only rewrite the transfer rules file if there was a change
        if self.rulesChanged:

            # Convert back the problem characters in the transfer results file back to what they were. Restore the backup biling. file
            RunApertium.unfixProblemCharsRuleFile(os.path.join(trFile))

        # Load the target text contents into the results edit box
        try:
            with open(tgtFile, encoding='utf-8') as targetResultFile:

                targetOutput = targetResultFile.read()

        except:
            errMsg = _translate('LiveRuleTesterTool', 'Problem opening file: {tgtFile}.').format(tgtFile=Utils.shortenPathForDisplay(tgtFile))
            self.ui.TargetTextEdit.setPlainText(errMsg)
            self.unsetCursor()
            return

        # Create a <p> html element
        pElem = ET.Element('p')

        RTLflag = self.hasRTLdata(targetOutput[:len(targetOutput)//2])

        # Process advanced results differently (which doesn't apply to post chunk, because we get normal data stream in that case)
        if self.advancedTransfer and self.ui.tabRules.currentIndex() != 2: # 'tab_postchunk_rules'

            # Testbed.py function
            processAdvancedResults(targetOutput, pElem, RTLflag, dummy=True, punctuationPresent=True)

        else:
            # Parse the lexical units. This will give us tokens before, between and after each lu. E.g. ^hi1.1<n>$ ^there2.3<dem><pl>$ gives ['', 'hi1.1<n>', ' ', 'there2.3<dem><pl>', '']
            tokens = re.split(r'\^|\$', targetOutput)

            # Process pairs of tokens (punctuation and lexical unit) ignore the punctuation (spaces)
            for i in range(0, len(tokens)-1, 2):

                # Turn the lexical units into color-coded html.
                processLexicalUnit(tokens[i+1]+' ', pElem, self.hasRTLdata(targetOutput[:len(targetOutput)//2]), True) # last parameter: show UNK categories

        # The p element now has one or more <span> children, turn them into an html string
        htmlVal = ET.tostring(pElem, encoding='unicode')

        # If we only have a paragraph element, we got no output.
        if htmlVal == '<p />':

            htmlVal = _translate('LiveRuleTesterTool', 'The rules produced no output.')

        self.ui.TargetTextEdit.setText(htmlVal)

        # Store the actual data stream in __lexicalUnits for use elsewhere when in advanced mode. Store the html in another member.
        if self.advancedTransfer:

            if self.ui.tabRules.currentIndex() == 0: # 'tab_transfer_rules':

                self.__transferHtmlResult = htmlVal
                self.__transferLexicalUnitsResult = targetOutput
                self.__tranferPrevSourceHtml = self.getActiveSrcTextEditVal()
                self.__tranferPrevSourceLUs = self.getActiveLexicalUnits()

            elif self.ui.tabRules.currentIndex() == 1: # 'tab_interchunk_rules':

                self.__interchunkHtmlResult = htmlVal
                self.__interchunkLexicalUnitsResult = targetOutput
                self.__interchunkPrevSource = self.getActiveSrcTextEditVal()
                self.__interchunkPrevSourceLUs = self.getActiveLexicalUnits()

            else: # 'tab_postchunk_rules':
                
                self.__postchunkPrevSource = self.getActiveSrcTextEditVal()
                self.__postchunkPrevSourceLUs = self.getActiveLexicalUnits()

        # Fix up the output of the log file to colorize it and remove unneeded stuff
        newText = self.processLogLines(logFile, trFile)
        self.ui.LogEdit.setText(newText)

        self.rulesChanged = False
        self.unsetCursor()

    def processLogLines(self, logFile, rulesFile):

        retStr = ''

        # Process advanced (chunk) data differently. Interchunk and Postchunk phases have the chunk format
        if self.advancedTransfer and self.ui.tabRules.currentIndex() != 0: # transfer tab

            processFunc = processAdvancedResults
        else:
            processFunc = processLexicalUnit

        # How many units each rule matches, read from the very rules file that was compiled and run for this phase, so its rule numbers are the ones the log reports.
        ruleInfo = getTransferRuleInfo(rulesFile)

        # Pull the rule applications out of the log. The tester runs one phase at a time and gives each phase its own log file, so there is no need to say which tool's lines to take - a toolName of
        # None takes them all. Picking the units out of a trace line is fiddly enough (a lemma can hold spaces, a tag can hold a slash) that it lives in Testbed, shared with the testbed's own use of it.
        for ruleNum, lexUnitList in parseAppliedRulesLog(logFile, toolName=''):

            # Show only what the rule matched. Apertium reads one unit past a match to find out the match is over and prints that one alongside the matched ones, but the rule did nothing to it, so
            # leaving it in would misrepresent what the rule did. The rule's own pattern says how many units it takes. Without a readable rules file (patternLength of 0) the window is left whole.
            ruleComment, patternLength = ruleInfo.get(ruleNum, ('', 0))

            if patternLength:

                lexUnitList = lexUnitList[:patternLength]

            # Create a <p> html element
            paragraphEl = ET.Element('p')

            # Start the span with 'Applied rule' + #, the word translated and the number padded to two digits so the rows line up under one another
            ruleStr = _translate('LiveRuleTesterTool', 'Applied rule ') + str(ruleNum).zfill(2)
            outputLUSpan(paragraphEl, CHUNK_GRAM_CAT_COLOR, f'{ruleStr}: ', self.__sentModel.getRTL())

            # process all the lexical units
            for lexUnit in lexUnitList:

                # Mark up the lexical unit with color, etc.
                processFunc(lexUnit+' ', paragraphEl, self.__sentModel.getRTL(), True)

            # Round the row off with the rule's name from the rules file, in parentheses, so it says which rule fired rather than only which number it is. A rule with no comment just ends with its units.
            if ruleComment:

                outputLUSpan(paragraphEl, CHUNK_GRAM_CAT_COLOR, f'({ruleComment})', self.__sentModel.getRTL())

            # Convert the ET element to an html string and add it to the rest
            retStr += ET.tostring(paragraphEl, encoding='unicode')

        return retStr

    def ZoomIncreaseTargetClicked(self):

        myFont = self.ui.SynthTextEdit.font()
        self.setTargetWidgetsFont(myFont.pointSizeF() * ZOOM_INCREASE_FACTOR)

    def ZoomDecreaseTargetClicked(self):

        myFont = self.ui.SynthTextEdit.font()
        self.setTargetWidgetsFont(myFont.pointSizeF() * 1/ZOOM_INCREASE_FACTOR)

    def ZoomIncreaseSourceClicked(self):

        myFont = self.ui.SelectedSentencesEdit.font()
        self.setSourceWidgetsFont(myFont.pointSizeF() * ZOOM_INCREASE_FACTOR)

    def ZoomDecreaseSourceClicked(self):

        myFont = self.ui.SelectedSentencesEdit.font()
        self.setSourceWidgetsFont(myFont.pointSizeF() * 1/ZOOM_INCREASE_FACTOR)

    def setTargetWidgetsFont(self, fontSize):

        myFont = self.ui.SynthTextEdit.font()
        myFont.setPointSizeF(fontSize)

        self.ui.SynthTextEdit.setFont(myFont)
        self.ui.TargetTextEdit.setFont(myFont)

        # A line of the new font is a different height, so re-figure how far these boxes are allowed to shrink.
        self.applyOneLineBoxMinimums()

    def setSourceWidgetsFont(self, fontSize):

        myFont = self.ui.SelectedSentencesEdit.font()
        myFont.setPointSizeF(fontSize)

        self.ui.SelectedSentencesEdit.setFont(myFont)
        self.ui.SelectedWordsEdit.setFont(myFont)
        self.ui.listSentences.setFont(myFont)
        self.ui.SentCombo.setFont(myFont)
        self.ui.LogEdit.setFont(myFont)

        # Set the font size of all the check boxes. This may cause a label to not fit, but on reload or click on another sentence, the check box label gets resized.
        for check in self.__checkBoxList:

            check.setFont(myFont)

        # Set the tooltip size globally
        QToolTip.setFont(myFont)

        # A line of the new font is a different height, so re-figure how far these boxes are allowed to shrink.
        self.applyOneLineBoxMinimums()

RESTART_MODULE = 0
ERROR_HAPPENED = 1
NO_ERRORS = 2
START_LOG_VIEWER = 3
START_RULE_ASSISTANT = 4
START_REPLACEMENT_EDITOR = 5
START_TESTBED_EDITOR = 6

def readTestLexicalUnits(testForTester, report):

    # Parse the lexical units of a test sent to the tester. Returns the list of LexicalUnit objects, or None (after a warning) if they don't parse - e.g. an incomplete lemma typed into the
    # Testbed Editor - in which case the tester opens on the source text as usual.
    lexParser = LexicalUnitParser(testForTester.lexicalUnits)

    if not lexParser.isWellFormed() or not lexParser.getLexicalUnits():

        report.Warning(_translate('LiveRuleTesterTool', 'The lexical units of the test could not be read, so the tester is starting on the source text as usual.'))
        return None

    return lexParser.getLexicalUnits()

def buildTemporarySentence(testLexUnits):

    # Build the one sentence of the Temporary Text from a test's lexical units: a (surface form, data stream) tuple per lexical unit, the same shape getSentenceList gives for a real text.
    sentence = []

    for lexUnit in testLexUnits:

        # The word shown on the check box is the headword without its homograph number. Sentence punctuation has none to take off.
        surfaceForm = lexUnit.getHeadWord()

        if lexUnit.getGramCat() != SENT:

            surfaceForm = re.sub(r'\d+$', '', surfaceForm)

        sentence.append((surfaceForm, lexUnit.toApertiumString(escape=False)))

    return sentence

def getSentenceList(DB, report, configMap, contents):

    # Read a text's interlinear data and return it as a list of sentences, each a list of (surface form, data stream) tuples, or None after reporting an error. If a TreeTran output file is
    # configured, the words of each parsed sentence come in TreeTran's order.
    segment_list = []

    # Check if we are using TreeTran for sorting the text output
    treeTranResultFile = ReadConfig.getConfigVal(configMap, ReadConfig.ANALYZED_TREETRAN_TEXT_FILE, report)

    if not treeTranResultFile:
        TreeTranSort = False
    else:
        TreeTranSort = True

    if TreeTranSort:

        # Check if we are using an Insert Words File for TreeTran
        treeTranInsertWordsFile = ReadConfig.getConfigVal(configMap, ReadConfig.TREETRAN_INSERT_WORDS_FILE, report)

        if not treeTranInsertWordsFile:

            insertWordsFile = False
        else:
            insertWordsFile = True

            insertWordsList = InterlinData.getInsertedWordsList(treeTranInsertWordsFile, report, DB)

            if insertWordsList == None:

                return None # error already reported

        # We need to also find the TreeTran output file, if not don't do a Tree Tran sort. Just open it (and let the with block close it) to confirm it exists and is readable.
        try:
            with open(str(treeTranResultFile), encoding='utf-8'):

                pass

        except:
            report.Error(_translate('LiveRuleTesterTool', 'There is a problem with the Tree Tran Result File path: {file}. Please check the configuration file setting.').format(file=Utils.shortenPathForDisplay(treeTranResultFile)))
            return None

        # Get the list of guids from the TreeTran results file
        treeSentList = InterlinData.getTreeSents(treeTranResultFile, report)

        if treeSentList == None:

            return None # error already reported

        # Get log info. that tells us which sentences have a syntax parse and # words per sent
        logInfo = InterlinData.importGoodParsesLog()

    # Get various bits of data for the get interlinear function
    interlinParams = InterlinData.initInterlinParams(configMap, report, contents)

    # Check for an error
    if interlinParams == None:

        return None

    # Get interlinear data. A complex text object is returned.
    myText = InterlinData.getInterlinData(DB, report, interlinParams)

    if TreeTranSort:

        segment_list = []

        # If we are using an Insert Words file, add the words to the text object
        if insertWordsFile == True:

            myText.addInsertedWordsList(insertWordsList)

        # create a map of bundle guids to word objects. This gets used when the TreeTran module is used.
        myText.createGuidMaps()

        p = 0
        noParseSentCount = 0

        # Loop through each sent
        for sentNum, (_, parsed) in enumerate(logInfo):

            tupList = []

            # If we have a parse for a sentence, TreeTran may have rearranged the words.
            # We need to put them out in the new TreeTran order.
            if parsed == True:

                myTreeSent = treeSentList[p]

                myFLExSent = myText.getSent(sentNum)
                if myFLExSent is None:

                    report.Error(_translate('LiveRuleTesterTool', 'Sentence {sentNum} from TreeTran not found').format(sentNum=sentNum))
                    return None

                # Output any punctuation preceding the sentence.
                prePuncTupList = myFLExSent.getSurfaceAndDataPrecedingSentPunc()
                tupList.extend(prePuncTupList)

                # Loop through each word in the sentence and get the Guids
                for wrdNum in range(0, myTreeSent.getLength()):

                    myGuid = myTreeSent.getNextGuidAndIncrement()

                    if not myGuid:

                        report.Error(_translate('LiveRuleTesterTool', 'Null Guid in sentence ') + str(sentNum+1) + ', word ' + str(wrdNum+1))
                        break

                    # If we couldn't find the guid, see if there's a reason
                    if myFLExSent.haveGuid(myGuid) == False:

                        # Check if the reason we didn't have a guid found is that it got replaced as part of a complex form replacement
                        nextGuid = myTreeSent.getNextGuid()

                        if nextGuid is None or myFLExSent.notPartOfAdjacentComplexForm(myGuid, nextGuid) == True:

                            report.Warning(_translate('LiveRuleTesterTool', 'Could not find the desired Guid in sentence ') + str(sentNum+1) + ', word ' + str(wrdNum+1))
                    else:
                        surface, data = myFLExSent.getSurfaceAndDataForGuid(myGuid)
                        tupList.append((surface,data))

                # Output any punctuation at the of the sentence.
                postPuncTupList = myFLExSent.getSurfaceAndDataFinalSentPunc()
                tupList.extend(postPuncTupList)

                p += 1

            # No syntax parse from PC-PATR. Put words out in their default order since TreeTran didn't rearrange anything.
            else:
                noParseSentCount += 1

                # Get the sentence in question
                myFLExSent = myText.getSent(sentNum)

                if myFLExSent == None:

                    report.Error(_translate('LiveRuleTesterTool', 'Sentence: {sentNum} not found. Check that the right parses are present.').format(sentNum=sentNum))
                    continue

                myFLExSent.getSurfaceAndDataTupleList(tupList)

            segment_list.append(tupList)

        report.Info(_translate('LiveRuleTesterTool', "Exported: {num} sentence(s) using TreeTran results.").format(num=str(len(logInfo))))

        if noParseSentCount > 0:
            report.Warning(_translate('LiveRuleTesterTool', 'No parses found for {num} sentence(s).')).format(num=str(noParseSentCount))

    else:
        # Normal, non-TreeTran processing
        if myText.haveData() == True:

            # Get pairs of surface forms with word data
            segment_list = myText.getSurfaceAndDataTupleListBySent()

    return segment_list

def RunModule(DB, report, configMap, ruleCount=None, app=None, testForTester=None):

    # Run the tester once. Returns one of the codes above.

    # Get needed configuration file properties
    sourceText = ReadConfig.getConfigVal(configMap, ReadConfig.SOURCE_TEXT_NAME, report)
    bilingFile = ReadConfig.getConfigVal(configMap, ReadConfig.BILINGUAL_DICTIONARY_FILE, report)
    sentPunc = ReadConfig.getConfigVal(configMap, ReadConfig.SENTENCE_PUNCTUATION, report)

    # check for errors
    if not (sourceText and bilingFile and sentPunc):
        return ERROR_HAPPENED

    matchingContentsObjList = []
    textObjList = []

    # Create a list of source text names
    sourceTextList = Utils.getSourceTextList(DB, matchingContentsObjList, textObjList)

    segment_list = []
    temporaryTextOrigin = None
    selectedWords = None

    # A test sent from the Testbed Log Viewer or the Testbed Editor goes in a Temporary Text of its own, all its words checked (see STARTING FROM A TEST). No text is read for it.
    if testForTester is not None:

        testLexUnits = readTestLexicalUnits(testForTester, report)

        if testLexUnits is not None:

            segment_list = [buildTemporarySentence(testLexUnits)]
            selectedWords = list(range(min(len(segment_list[0]), MAX_CHECKBOXES)))
            temporaryTextOrigin = testForTester.origin
            report.Info(_translate('LiveRuleTesterTool', 'Starting {moduleName} with the words of the test in a temporary text.').format(moduleName=docs[FTM_Name]))

    # Otherwise read the text in the Source Text Name setting.
    if temporaryTextOrigin is None:

        if sourceText not in sourceTextList:

            report.Error(_translate('LiveRuleTesterTool', 'The text named: {name} not found.').format(name=sourceText))
            return ERROR_HAPPENED

        contents = matchingContentsObjList[sourceTextList.index(sourceText)]
        textObj = textObjList[sourceTextList.index(sourceText)]
        segment_list = getSentenceList(DB, report, configMap, contents)

        if segment_list is None:

            return ERROR_HAPPENED

        report.Info(_translate("LiveRuleTesterTool", "Starting {moduleName} for text: {sourceTextName}.").format(moduleName=docs[FTM_Name], sourceTextName=sourceText), DB.BuildGotoURL(textObj))

    if len(segment_list) > 0:

        # if the bilingual file path is relative, add on the current directory
        if re.search(':', bilingFile):

            pass
        else:
            pwd = os.getcwd()
            bilingFile = os.path.join(pwd, bilingFile)

        # Supply the segment list to the main windowed program
        window = Main(segment_list, bilingFile, sourceText, DB, configMap, report, sourceTextList, ruleCount=ruleCount, sentPunc=sentPunc, temporaryTextOrigin=temporaryTextOrigin)

        if window.retVal == False:

            report.Error(_translate('LiveRuleTesterTool', 'An error occurred getting things initialized.'))
            return ERROR_HAPPENED

        # The Testbed Log Viewer or the Testbed Editor sent a test here, so start with its words checked in the Temporary Text.
        if selectedWords is not None:

            window.selectTestWords(0, selectedWords)

        window.show()

        if app:
            app.exec()

        # Save the needed attributes then explicitly destroy window before Python garbage clean up runs, to prevent QThreadStorage/mutex destruction-ordering crashes
        restartTester         = window.restartTester
        startTestbedLogViewer = window.startTestbedLogViewer
        startRuleAssistant    = window.startRuleAssistant
        startTestbedEditor    = window.startTestbedEditor
        startReplacementEditor= window.startReplacementEditor
        window.deleteLater()
        del window

        # If the user changed the source text combo, the restart member is set to True. The actual close/reopen of the project happens in MainFunction, which owns the DB variable that the restart loop reuses (a reassignment here would be local to RunModule and lost).
        if restartTester:

            return RESTART_MODULE

        elif startTestbedLogViewer:

            return START_LOG_VIEWER

        elif startRuleAssistant:

            return START_RULE_ASSISTANT

        elif startReplacementEditor:

            return START_REPLACEMENT_EDITOR

        elif startTestbedEditor:

            return START_TESTBED_EDITOR
    else:
        report.Error(_translate('LiveRuleTesterTool', 'This text has no data.'))
        return ERROR_HAPPENED

    return NO_ERRORS

def MainFunction(DB, report, modify=False, ruleCount=None, testForTester=None):

    translators = []
    app = QApplication.instance()

    if app is None:
        app = QApplication(['FLExTrans'])

    Utils.loadTranslations(librariesToTranslate + [TRANSL_TS_NAME], 
                           translators, loadBase=True)

    retVal = RESTART_MODULE
    loggedStart = False

    OldRuleHistoryConversion.convert(report)  # TEMPORARY (old rule history conversion) - delete this line and the import when Lib/OldRuleHistoryConversion.py goes.

    # Have a loop of re-running this module so that when the user changes to a different text, the window restarts with the new info. loaded
    while retVal == RESTART_MODULE:

        configMap = ReadConfig.readConfig(report)
        if not configMap:
            retVal = ERROR_HAPPENED
            break

        if not loggedStart:

            # Log the start of this module on the analytics server if the user allows logging.
            Mixpanel.LogModuleStarted(configMap, report, docs[FTM_Name], docs[FTM_Version])
            loggedStart = True

        retVal = RunModule(DB, report, configMap, ruleCount, app, testForTester)

        # A test is used for the one run it was sent to. The Testbed Log Viewer and Testbed Editor branches below set a new one when the user sends another test.
        testForTester = None

        # The user changed the source text combo, so close and reopen the project to clear the cache so that source text changes will be detected.
        if retVal == RESTART_MODULE:

            # Reopen by the project's path, since the bare name can't be opened when the project is outside the standard FLEx Projects folder.
            savedDBName = Utils.projectOpenName(DB)

            # Close and reopen the same FLExProject object rather than making a new one. FlexTools holds a reference to this object and closes it when the module finishes, so a new object
            # would never get closed (leaving its lock and any pending saves) while FlexTools closed one that was already closed. Closing disposes of the LCM cache and reopening builds a new one.
            DB.CloseProject()

            try:
                DB.OpenProject(savedDBName, writeEnabled=True)
            except:
                report.Error(_translate('LiveRuleTesterTool', 'There was an error opening project: {DBname}. Perhaps the project is open and the sharing option under FieldWorks Project Properties has not been clicked.').format(DBname=savedDBName))

                # Bail out rather than looping with a closed project.
                retVal = ERROR_HAPPENED
                break

            ruleCount = None

        elif retVal == START_RULE_ASSISTANT:

            from RuleAssistantPy import MainFunction as RA
            from RuleAssistantPy import docs as RA_docs
            report.Info(_translate('LiveRuleTesterTool', 'Running {name} (version {version})...').format(name=RA_docs[FTM_Name], version=RA_docs[FTM_Version]))
            ruleCount = RA(DB, report, modify, fromLRT=True)

            # Show we are re-running the LRT
            report.Info(_translate('LiveRuleTesterTool', 'Running {name} (version {version})...').format(name=docs[FTM_Name], version=docs[FTM_Version]))
            retVal = RESTART_MODULE

        elif retVal == START_TESTBED_EDITOR:

            from TestBedEditor import RunTestbedEditor as TE
            from TestBedEditor import docs as TE_docs
            report.Info(_translate('LiveRuleTesterTool', 'Running {name} (version {version})...').format(name=TE_docs[FTM_Name], version=TE_docs[FTM_Version]))

            # If the user closed the editor with its Open in Live Rule Tester button, this gives the selected test for the restarted tester to start on.
            testForTester, _ = TE(DB, report, modify)

            # Show we are re-running the LRT
            report.Info(_translate('LiveRuleTesterTool', 'Running {name} (version {version})...').format(name=docs[FTM_Name], version=docs[FTM_Version]))
            retVal = RESTART_MODULE
            ruleCount = None

        # Start the log viewer
        elif retVal == START_LOG_VIEWER:

            report.Info(_translate('LiveRuleTesterTool', 'Running {name} (version {version})...').format(name=TestbedLogViewer.docs[FTM_Name], version=TestbedLogViewer.docs[FTM_Version]))

            # If the user closed the viewer (or the Testbed Editor it opened) with an Open in Live Rule Tester button, this gives the selected test for the restarted tester to start on.
            testForTester = TestbedLogViewer.RunTestbedLogViewer(DB, report, modify)

            # Show we are re-running the LRT
            report.Info(_translate('LiveRuleTesterTool', 'Running {name} (version {version})...').format(name=docs[FTM_Name], version=docs[FTM_Version]))
            retVal = RESTART_MODULE
            ruleCount = None

        # Start the replacement dictionary editor
        elif retVal == START_REPLACEMENT_EDITOR:

            from ReplacementEditor import MainFunction as RE
            from ReplacementEditor import docs as RE_docs
            report.Info(_translate('LiveRuleTesterTool', 'Running {name} (version {version})...').format(name=RE_docs[FTM_Name], version=RE_docs[FTM_Version]))
            RE(DB, report, modify)

            # Show we are re-running the LRT
            report.Info(_translate('LiveRuleTesterTool', 'Running {name} (version {version})...').format(name=docs[FTM_Name], version=docs[FTM_Version]))
            retVal = RESTART_MODULE
            ruleCount = None

        else:
            ruleCount = None

#----------------------------------------------------------------
# The name 'FlexToolsModule' must be defined like this:
FlexToolsModule = FlexToolsModuleClass(runFunction = MainFunction,
                                       docs = docs)
#----------------------------------------------------------------
if __name__ == '__main__':
    FlexToolsModule.Help()
