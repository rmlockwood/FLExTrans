#
#   AIRules
#
#   Ron Lockwood
#   SIL International
#   7/2/26
#
#   Version 3.17.9 - 12/14/26 - Ron Lockwood
#    Fixes #1683. A key the provider rejects (401, or Gemini's 400 "API key not valid") now raises InvalidApiKeyError instead of the SDK's raw text, and guessKeyOwner recognizes which
#    provider a key belongs to from its prefix, so a Gemini key pasted into the Anthropic prompt can be caught and the user pointed at the AI Provider / AI Model settings.
#
#   Version 3.17.8 - 11/6/26 - Ron Lockwood
#    Anthropic now gets its JSON through structured outputs (output_config format) at high effort instead of a forced tool call, which claude-opus-5-5 and claude-sonnet-5-5 reject with
#    a 400. Refreshed the model lists: claude-opus-5-5 default (with sonnet-5-5, haiku-5-5, opus-5), Gemini's retiring 2.5 pair dropped, gpt-6-sol default (with gpt-6-luna and the 5.6 trio).
#
#   Version 3.17.7 - 10/20/26 - Ron Lockwood
#    Fixes #1639. Run the Apertium rule compiler with CREATE_NO_WINDOW so no console window flashes when FLExTrans runs under pyw.
#
#   Version 3.17.6 - 9/3/26 - Ron Lockwood
#    Added isWellFormed, so a caller can ask whether a candidate rule parses before handing it to something that will parse it (the preview renderer, spliceIntoTemp, applyRule) rather
#    than each of them catching ParseError for itself.
#
#   Version 3.17.5 - 9/3/26 - Ron Lockwood
#    A rule the model cut off part-way through no longer escapes the validation loop as a raw parser error. spliceIntoTemp is the first thing to parse the candidate, so its ET.ParseError
#    was reaching the user as "unclosed token: line 1, column 1720" in a bare error box, with no retry; generateValidatedRule now turns it into the same well-formedness text validateFile
#    produces, feeds it back, and retries. friendlyValidationSummary gained a case for it, since a cut-off answer is not the same complaint as tags that don't match up.
#
#   Version 3.17.4 - 9/3/26 - Ron Lockwood
#    A model name the provider no longer serves now raises UnknownModelError (new, carrying the provider display name and the model) instead of letting the SDK's raw 404 through. All three
#    providers map their 404 to it: anthropic.NotFoundError, Gemini's APIError with code 404 (its handler now reads the code once for both 429 and 404), and openai.NotFoundError.
#
#   Version 3.17.3 - 9/3/26 - Ron Lockwood
#    Refreshed each provider's model list to the models currently offered: claude-opus-5 (with 4-8, sonnet-5 and haiku-4-5) for Anthropic, gemini-3.8-flash (with the 3.x flash-lite and pro
#    models alongside the 2.5 pair) for Gemini, and the gpt-5.6 sol/terra/luna trio for OpenAI. Each provider's docstring now says what its free tier covers and how the models rank on cost.
#
#   Version 3.17.2 - 9/2/26 - Ron Lockwood
#    Added the code description block at the top with an overview, the prompt, validation and code structure.
#
#   Version 3.17.1 - 9/2/26 - Ron Lockwood
#    applyRule's backup of the transfer file now goes in Output\rule-file-history through RuleFileHistory, and it refuses to write the rule if that copy can't be made.
#
#   Version 3.17 - 8/26/26 - Ron Lockwood
#    Bumped version.
#
#   Version 3.16.23 - 7/29/26 - Ron Lockwood
#    Tightened the detected "language" code so example rules/comments in another language no longer sway it: the language description and a new line pinned to the USER REQUEST section
#    both say to judge the code from the user's request text alone (ignoring project data, examples, existing rules, and macro definitions) and to default to "en" when it's too short.
#
#   Version 3.16.22 - 7/29/26 - Ron Lockwood
#    Human-readable text (rule comments and explanations) now uses the interface's plain-language words for positions and macro parameters: "item N" instead of pos/pos="N"/"position N" and
#    "with item N" instead of with-param/"parameter N", matching the labels TransferPreview shows the user. Updated EXPLAIN_STYLE_ACTION and added a convention to WorkOnRulesWithAI-Conventions.md.
#
#   Version 3.16.21 - 7/28/26 - Ron Lockwood
#    A modification now keeps a running authorship history: markAuthorship carries the rule's existing authorship comments (read from the on-disk rule/macro via getRuleXmlByComment,
#    which now handles macros too) forward beneath the new stamp instead of replacing the previous one, so each edit prepends a newest-first record rather than overwriting it.
#
#   Version 3.16.20 - 7/27/26 - Ron Lockwood
#    Fixes #1470. Added friendlyValidationSummary, which turns the raw validation error text (expat's "mismatched tag..." or the compiler's diagnostics) into one plain-language sentence; the
#    dialog leads its "could not build a valid rule" message with this (translated) and keeps the raw text behind "Show Details".
#
#   Version 3.16.19 - 7/24/26 - Ron Lockwood
#    The explain prompt now tells the model to describe the action in plain words instead of quoting the rule's XML mechanics: no clip/lit-tag/part/pos/side vocabulary, and the output word described
#    by its base form and tags rather than in Apertium's ^lemma<tag><tag>$ lexical-unit notation. New EXPLAIN_STYLE_ACTION block, sent for both rule and macro explanations.
#
#   Version 3.16.18 - 7/16/26 - Ron Lockwood
#    The macro-name token pattern now also recognizes the bare lowercase-m form (mCopyGender - a lowercase m directly followed by a capitalized name), not only m_snake_case, so a macro
#    referenced that way in a description is spotted. The capital keeps it from matching ordinary m-words like "modify"/"move".
#
#   Version 3.16.17 - 7/16/26 - Ron Lockwood
#    findMacroMentions now flags a mistyped macro name that is a plain word (e.g. "call the macro asldkjfsdf") as missing, not just m_-style or identifier-shaped tokens: a word next to
#    "macro" that isn't a common function word (UILanguages.MACRO_STOP_WORDS) and doesn't match an existing macro is reported, while prose like "the macro that copies gender" is left alone.
#
#   Version 3.16.16 - 7/16/26 - Ron Lockwood
#    A malformed (e.g. truncated) JSON reply from Gemini or OpenAI now raises an error that names the provider/model and suggests retrying, instead of a bare "Unterminated string" parse
#    error. The authorship comment no longer pads its sentence with spaces inside the <!-- -->, matching the house comment style.
#
#   Version 3.16.15 - 7/16/26 - Ron Lockwood
#    The shipped sample/reference definitions (m_sample, v_sample, l_sample, a_sample) are now excluded from the definition summary and style examples sent to the AI, alongside the existing
#    "Sample logic to copy and paste" rule; the m_sample macro is also kept out of the macro picker and reference macros (never shown, modified, explained, or sent). See SAMPLE_DEF_NAMES.
#
#   Version 3.16.14 - 7/16/26 - Ron Lockwood
#    The macro-mention regexes are now built from per-UI-language word lists (UILanguages.MACRO_NOUNS / MACRO_NAMING_WORDS) instead of hard-coded English/German spellings, so each UI
#    language's ways of saying 'the macro called X' are recognized and new languages can add theirs in one place.
#
#   Version 3.16.13 - 7/16/26 - Ron Lockwood
#    Macro support: rules AND macros can now be created, modified, and explained (isMacro flows through buildUserContent, spliceIntoTemp, markAuthorship, generateValidatedRule, and applyRule);
#    extractExistingDefs also returns a {name: def-macro-XML} map; macros a rule calls (recursively) and macros the user's request names (partial match) can be gathered into the prompt
#    (findCalledMacroNames / collectCalledMacros / findMacroMentions); the explain prompt now asks for Markdown, plain non-technical wording, no angle-bracket tags, and an opening walk-through
#    of what each pattern item's category matches; the reference rule "Sample logic to copy and paste" is excluded from the rule list, the prompt summary, and the style examples.
#
#   Version 3.16.12 - 7/10/26 - Ron Lockwood
#    Dropped the transfer.dtd dependency: apertium-preprocess-transfer validates without the DTD present (as in the published Build makefile), so generateValidatedRule no longer copies a DTD
#    into its scratch dir and validateFile no longer takes a dtdPath. The written temp file keeps its DOCTYPE (matching real transfer files; XXE resolves it via its own addon).
#
#   Version 3.16.11 - 7/10/26 - Ron Lockwood
#    Type fix: getSampleRulesAndMacros and extractExistingDefs now type transferPath as Optional[str] (it defaults to None), with an assert documenting that a root or a transferPath must be given.
#
#   Version 3.16.10 - 7/9/26 - Ron Lockwood
#    Added parseTransferFile so the transfer file is parsed only once at startup: extractExistingDefs and getSampleRulesAndMacros now accept a pre-parsed root (the module parses once
#    and passes it to both) instead of each re-reading and re-parsing the whole file.
#
#   Version 3.16.9 - 7/7/26 - Ron Lockwood
#    Review fixes: applyRule's modify now locates the rule to replace via an XML parse (robust to escaped chars / quote style in the comment) and replaces it by position, refusing to
#    write rather than silently appending a duplicate when it can't match; the generate scratch directory is removed in a finally; very large def-cat/def-list member lists are capped in
#    the prompt summary with a "(… N more)" marker.
#
#   Version 3.16.8 - 7/7/26 - Ron Lockwood
#    extractExistingDefs also returns a {comment: rule-XML} map built in the same parse, so the dialog can cache it and render a picked rule's preview without re-reading the file.
#
#   Version 3.16.7 - 7/6/26 - Ron Lockwood
#    buildUserContent takes optional interlinearized source/target example data (pasted by the user in the dialog's data grids) and adds it to the prompt as its own sections.
#
#   Version 3.16.6 - 7/6/26 - Ron Lockwood
#    The explain mode's language is now named in the prompt (buildUserContent's explainLang is a language name, e.g. "Spanish", not an ISO code), so the user can request any language.
#
#   Version 3.16.5 - 7/5/26 - Ron Lockwood
#    New explain task: each provider's generate() now takes a task argument selecting the rule schema or a new explanation schema and returns the parsed JSON dict; explainRule() asks
#    for a thorough plain-language explanation of an existing rule (answered in the interface language via buildUserContent's explain mode).
#
#   Version 3.16.4 - 7/4/26 - Ron Lockwood
#    The prompt's definition summary now enumerates the contents of each def-cat (the cat-item tags, and the lemma when a category is lemma-specific) and each def-list (its items),
#    instead of only listing category and list names.
#
#   Version 3.16.3 - 7/4/26 - Ron Lockwood
#    The authorship-stamp date/time is now localized to the interface language: markAuthorship / generateValidatedRule accept a preformatted whenStr from the Qt-side caller, with a
#    plain English date as the standalone fallback. The authorship sentences are also whole localized sentences (chosen by mode) rather than a verb interpolated into a fixed frame.
#
#   Version 3.16.2 - 7/4/26 - Ron Lockwood
#    API keys are now stored per provider in the credential vault (a slot per provider name), so switching providers no longer loses a previously entered key. The old single-slot key
#    is migrated to the active provider's slot on first read.
#
#   Version 3.16.1 - 7/3/26 - Ron Lockwood
#    Added the OpenAI (ChatGPT) provider, made Gemini's free model the default, per-provider model lists for the Settings tool, optional prompt/response logging for debugging, and
#    prompt grounding with the project's longest rules and macros.
#
#   Version 3.16 - 7/2/26 - Ron Lockwood
#    Prototype. Core logic for the "Work on Rules with AI" module: assemble the prompt, call the configured AI provider (Anthropic by default, Gemini or others selectable) to generate or
#    modify an Apertium transfer rule, and run the generated rule through a DTD + compile validation-retry loop. No Qt and no FLEx dependencies here so it can be exercised standalone.
#
#   OVERVIEW (AI generated, then edited)
#
#   This file is the whole brain of the AI Rule Studio module: it assembles the prompt, calls the configured AI provider, validates what comes back, and writes the approved rule into the transfer
#   file. The module that goes with it (Modules/WorkOnRulesWithAI.py) is the dialog around this - it collects what the user typed, shows the result, asks for approval and does the translating.
#   Nothing here imports Qt, FLEx or flextoolslib, deliberately, so this file can be exercised from a plain Python prompt and unit tested without a FLEx project (see unit_tests/test_AIRules.py).
#
#   Three things can be asked for: create a new rule, modify an existing one, and explain an existing one in plain language. A rule and a macro (a def-macro) travel the same paths - the isMacro flag
#   that runs through buildUserContent, spliceIntoTemp, markAuthorship, generateValidatedRule and applyRule is what switches the wording, the element asked for, and how the target is identified: a
#   rule by its comment attribute, a macro by its n attribute.
#
#   THE PROMPT
#
#   The prompt is deliberately split into a part that never changes and a part that does, because the unchanging part caches at the provider and the changing part doesn't:
#    - The system instruction (buildSystemInstruction) is the house conventions file plus the longest few rules and macros out of the project's own transfer file, as style examples. It is identical
#      request after request, so it caches well. The transfer DTD is deliberately NOT sent - it is thousands of tokens the model doesn't need, and the validation pass below is the real structural check.
#    - The user content (buildUserContent) is everything that varies: the project's real categories and features, a summary of the definitions already in the transfer file so the model reuses them
#      instead of inventing near-duplicates, any interlinearized example data the user pasted, the definitions of any macros involved, the rule being modified or explained, and the user's request.
#
#   The reply comes back as structured JSON rather than free text - each provider is handed the same schema (RULE_SCHEMA for a rule, EXPLAIN_SCHEMA for an explanation) in whatever form that provider
#   supports - so the rule XML, the new definitions, the explanation and the detected language arrive as separate fields with no prose to parse. The language field is what lets the dialog answer the
#   user in the language they wrote their request in, and the prompt is careful to pin that judgement to the request text alone: everything else in the prompt is project data that may be in any
#   language and must not sway it.
#
#   PROVIDERS AND KEYS
#
#   A provider is a small class with a name, a display name, a default model, a model list, makeClient() and generate() - Anthropic, Gemini and OpenAI are implemented, and adding another means
#   writing those two methods and registering the class in PROVIDERS. Engine bundles a provider with its client and the chosen model and is what the rest of the module passes around, so nothing
#   below the provider layer knows which service is being used. Each provider's SDK is imported inside its own makeClient(), so only the SDK of the provider actually in use has to be installed.
#
#   Each generate() also translates the three SDK errors that deserve a plain-language message into the module's own exceptions: a 429 becomes RateLimitError (with the retry delay when the response
#   gives one), a 404 on the model name becomes UnknownModelError, which names the provider and the model and points at the AIRulesModel setting - the usual cause is a model that the provider
#   has retired since the setting was chosen - and a rejected key becomes InvalidApiKeyError. Everything else propagates as-is; the dialog shows the raw text for those.
#
#   The rejected-key case has a common, specific cause: the key prompt names the configured provider, but a user holding a key from another service pastes it in anyway (issue #1683). Each
#   provider's keys carry a recognizable prefix, so guessKeyOwner can tell whose key it is - the dialog uses it to warn when the key is entered and to name the likely mistake when it is rejected.
#   The guess is only a hint: a prefix no provider claims returns None, and a provider that changes its key format just loses the hint rather than having its key refused.
#
#   API keys are never written to a settings file. They live in the operating system's credential vault (keyring) in a slot per provider, so switching providers doesn't lose the key of the one being
#   switched away from. Prompt logging (PROMPT_LOG_PATH, off unless the AIRulesLogPrompts setting turns it on) writes every prompt and reply to a file for diagnosing a bad generation on a user's
#   machine; it is opt-in because those prompts contain project data.
#
#   VALIDATION
#
#   A rule the model returns is never trusted. generateValidatedRule() is the loop everything goes through: generate, stamp it with the authorship comment, splice it into a COPY of the transfer file
#   in a scratch directory, and validate that copy. Validating is a well-formedness parse with the standard library plus a run of apertium-preprocess-transfer, the real Apertium compiler, which is
#   the authoritative check that the rule fits the transfer grammar. On a failure the errors are appended to the prompt and the model is asked again, up to MAX_VALIDATION_ATTEMPTS times. The last
#   candidate is returned either way, valid or not, and the caller looks at RuleResult.valid. friendlyValidationSummary() turns the raw compiler or parser error into one plain sentence for a user
#   who has no interest in what a mismatched tag is.
#
#   WRITING THE RULE
#
#   applyRule() writes into the real transfer file, and only after the user has approved the rule. It saves a copy of the file first, in the same Output\rule-file-history folder every other
#   rule-changing part of FLExTrans saves into, tagged before_AI_changes; if that copy can't be made it refuses to write at all, since the file it would overwrite is exactly what the copy protects.
#   The write itself is a text splice rather than a re-serialization of the XML tree, so every rule the user didn't touch stays byte-for-byte as it was instead of being reformatted. On a
#   modification the element to replace is located by parsing the file and matching that position against the raw-text spans; if the two don't line up it refuses rather than guess, because appending
#   a duplicate or replacing the wrong rule is worse than stopping. Each write prepends an authorship comment saying that the AI Assistant added or modified this and when, keeping the earlier stamps
#   beneath it so that a rule carries its whole edit history, newest first.
#
#   MACROS IN THE PROMPT
#
#   A rule that calls a macro can't be understood or modified without seeing what that macro does, so the macros a rule calls are gathered recursively (findCalledMacroNames, collectCalledMacros) and
#   sent along with it. Macros the user's request names in prose are gathered too (findMacroMentions), which is also how a mistyped macro name is caught and reported before a request is ever sent.
#   The patterns that spot 'the macro called X' are built from per-UI-language word lists in UILanguages.py, so each interface language recognizes its own ways of saying it.
#
#   The sample rule and sample definitions that ship in the transfer file template (SAMPLE_LOGIC_RULE_NAME and SAMPLE_DEF_NAMES) are filtered out everywhere - the rule picker, the definition summary
#   and the style examples - because they are placeholders rather than the project's own work, and would teach the model the wrong style.
#
#   CODE STRUCTURE
#
#   Top to bottom the file goes: the generation limits and the sample-name filters, the prompt-logging helper, the three provider errors that get a user-facing message of their own (RateLimitError for
#   a 429, UnknownModelError for a 404 on the model name, InvalidApiKeyError for a rejected key), the JSON schemas for the two tasks, the RuleResult dataclass, the three provider classes and the
#   PROVIDERS registry with its lookups (findProvider, getProvider, findModelOwner, guessKeyOwner), the credential-vault functions, Engine and buildEngine, then the prompt-building functions
#   (parseTransferFile, getSampleRulesAndMacros,
#   buildSystemInstruction, extractExistingDefs, the macro-gathering functions, buildUserContent), then the calls themselves (generateRule, explainRule), then the validation side (spliceIntoTemp,
#   validateFile, friendlyValidationSummary, markAuthorship, generateValidatedRule), and finally applyRule, which is the only thing here that writes the real transfer file.
#

import os
import re
import shutil
import tempfile
import datetime
import subprocess
import dataclasses
from typing import Optional, cast
import xml.etree.ElementTree as ET

# Qt-free by design (see the module comment), so importing these here keeps AIRules usable standalone.
import UILanguages
import RuleFileHistory

# Generation settings. The provider and model are chosen from config (see getProvider / buildEngine); these limits are provider-independent.
MAX_TOKENS = 16000
MAX_VALIDATION_ATTEMPTS = 3
# Cap on how many members of a single def-cat or def-list we spell out in the prompt summary. Typical categories/lists are well under this; the cap only bites on a project with an
# unusually large list, keeping one huge def-list from inflating the (uncached) per-request prompt without limit. When it bites, the omitted count is shown so nothing is silently dropped.
MAX_SUMMARY_ITEMS = 80
DEFAULT_PROVIDER = 'gemini'

# The reference rule that ships in the transfer-file template as sample logic to copy from. It is not a real rule of the project, so it is never shown in the rule picker and never sent to the
# AI in any form - not in the rule-name summary, not as a style example, and never as a rule to modify or explain.
SAMPLE_LOGIC_RULE_NAME = 'Sample logic to copy and paste'

# The sample/reference definitions that ship in the transfer-file template alongside SAMPLE_LOGIC_RULE_NAME - one placeholder per definition kind (macro, variable, list, attribute). Like the
# sample rule they are not real definitions of the project, so they are excluded from the definition summary sent to the AI and from the style examples; the sample macro is also kept out of the
# macro picker and the reference macros (so it is never shown, modified, explained, or sent). The one-letter prefixes make each name unique to its kind, so a single set can filter them all.
SAMPLE_DEF_NAMES = {'m_sample', 'v_sample', 'l_sample', 'a_sample'}

# When set (by the module, from the AIRulesLogPrompts setting), every prompt sent to the provider and every response received is appended to this file. Off by default for shipping;
# a support person can turn it on in the Settings tool (Full view) to debug on a user's machine. The log can contain project data, so it is opt-in only.
PROMPT_LOG_PATH: Optional[str] = None

def logPromptTraffic(title: str, text: str) -> None:
    '''Append one titled block to the prompt log when logging is enabled. Never raises - a broken log path must not break generation.'''

    if not PROMPT_LOG_PATH:
        return

    try:

        with open(PROMPT_LOG_PATH, 'a', encoding='utf-8') as fout:
            fout.write('===== {title} at {when} =====\n{text}\n\n'.format(title=title, when=datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), text=text))

    except OSError:
        pass

class RateLimitError(RuntimeError):
    '''A provider returned HTTP 429. Carries the provider display name and, when the response gave one, how many seconds to wait before retrying. Its str() is a clean,
    user-facing message (the callers show it directly).'''

    def __init__(self, providerDisplay: str, retryAfter: Optional[float] = None):

        self.providerDisplay = providerDisplay
        self.retryAfter = retryAfter
        super().__init__(str(self))

    def __str__(self):

        msg = '{provider} is rate limited (HTTP 429).'.format(provider=self.providerDisplay)

        if self.retryAfter:
            msg += ' Try again in about {n} seconds.'.format(n=int(round(self.retryAfter)))

        msg += (' Free tiers have low limits, and some models (e.g. gemini-3.1-pro-preview) are not available on the '
                'free tier at all. Wait and retry, choose a different model with the AIRulesModel setting, or '
                'enable billing on your account.')
        return msg

class UnknownModelError(RuntimeError):
    '''A provider answered HTTP 404 for the model name we sent: the model doesn't exist, has been retired since the AIRulesModel setting was chosen, or this key has no access to it. Carries
    the provider display name and the model name so the caller can name both and point the user at the setting to change, instead of showing the SDK's raw "model does not exist" text. Its
    str() is a clean, user-facing message (the module shows it directly); the dialog builds the localized equivalent from the same two fields.'''

    def __init__(self, providerDisplay: str, model: str):

        self.providerDisplay = providerDisplay
        self.model = model
        super().__init__(str(self))

    def __str__(self):

        return ('{provider} has no model named "{model}" (HTTP 404). It may have been retired, or your API key may not have access to it. Choose a current model with the AIRulesModel '
                'setting in the FLExTrans Settings tool.').format(provider=self.providerDisplay, model=self.model)

class InvalidApiKeyError(RuntimeError):
    '''A provider refused the API key (HTTP 401, or Gemini's 400 "API key not valid"). The usual cause is a key from a different service entered for the configured provider (issue #1683),
    otherwise a mistyped, revoked or expired key. Carries the provider display name so the dialog can build a localized message that points at the AI Provider / AI Model settings; its str()
    is the English equivalent.'''

    def __init__(self, providerDisplay: str):

        self.providerDisplay = providerDisplay
        super().__init__(str(self))

    def __str__(self):

        return ('{provider} did not accept your API key. Check that it is a {provider} key and that it is still valid. If the key is for a different AI service, change the AI Provider and '
                'AI Model settings in the FLExTrans Settings tool to match it.').format(provider=self.providerDisplay)

def parseRetryAfter(text: str) -> Optional[float]:
    '''Best-effort extraction of a retry delay (seconds) from a 429 error's text, covering both the "retry in 28.3s" phrasing and the "retryDelay": "28s" field.'''

    match = re.search(r'retry(?:Delay)?["\']?\s*[:\s]\s*["\']?in?\s*([\d.]+)\s*s', text, re.IGNORECASE)
    if not match:
        match = re.search(r'([\d.]+)\s*s(?:econds)?', text)

    if match:
        try:
            return float(match.group(1))
        except ValueError:
            return None

    return None

# Map a definition element's tag to the section it belongs in, so new definitions returned by the model land in the right place.
DEF_TAG_TO_SECTION = {
    'def-cat':   'section-def-cats',
    'def-attr':  'section-def-attrs',
    'def-var':   'section-def-vars',
    'def-list':  'section-def-lists',
    'def-macro': 'section-def-macros',
}

# The result shape both providers must return: the rule XML, any new supporting definitions, and a short explanation.
_RULE_XML_DESC = 'Exactly one <rule comment="...">...</rule> element - or, when the request asks for a macro, exactly one <def-macro n="...">...</def-macro> element. No wrapper, no DOCTYPE.'
_NEW_DEFS_DESC = 'Each string is one new <def-cat>/<def-attr>/<def-var>/<def-list>/<def-macro> element the rule needs and that does not already exist. Empty list if none.'
_EXPLANATION_DESC = 'One or two sentences describing what the rule does. Note here if the rule must be ordered before a more general rule.'
_LANGUAGE_DESC = ('The ISO 639-1 two-letter code of the detected language the user typed their own request/instruction in (e.g. "en", "es", "de", "fr", ...). Judge this ONLY by detecting the language that the user\'s request text is written in. '
                  'If you detect the user described the rule or macro in Swahili, return "sw"; if in Hausa, return "ha"; and so on. Ignore the '
                  'language of any example rules, rule comments, category names, definitions, or other reference material included in the prompt; those are context, not the request, and their language '
                  'must not sway this code. If the user\'s request text is empty or too short to tell, default to "en". Used to localize the rule preview.')

# Gemini structured-output schema (response_mime_type=application/json + response_schema).
RULE_SCHEMA = {
    'type': 'object',
    'properties': {
        'rule_xml': {'type': 'string', 'description': _RULE_XML_DESC},
        'new_defs': {'type': 'array', 'items': {'type': 'string'}, 'description': _NEW_DEFS_DESC},
        'explanation': {'type': 'string', 'description': _EXPLANATION_DESC},
        'language': {'type': 'string', 'description': _LANGUAGE_DESC},
    },
    'required': ['rule_xml', 'new_defs', 'explanation', 'language'],
    'propertyOrdering': ['rule_xml', 'new_defs', 'explanation', 'language'],
}

# Strict structured-output schema shared by Anthropic (output_config format json_schema) and OpenAI (response_format json_schema in strict mode). Both require additionalProperties: false
# and reject Gemini's propertyOrdering keyword, which is why Gemini keeps its own copy above.
STRICT_RULE_SCHEMA = {
    'type': 'object',
    'properties': {
        'rule_xml': {'type': 'string', 'description': _RULE_XML_DESC},
        'new_defs': {'type': 'array', 'items': {'type': 'string'}, 'description': _NEW_DEFS_DESC},
        'explanation': {'type': 'string', 'description': _EXPLANATION_DESC},
        'language': {'type': 'string', 'description': _LANGUAGE_DESC},
    },
    'required': ['rule_xml', 'new_defs', 'explanation', 'language'],
    'additionalProperties': False,
}

# The explain task: instead of producing a rule, the model returns a thorough plain-language explanation of an existing rule or macro. Same two schema shapes as the rule task.
_LONG_EXPLANATION_DESC = ('A thorough explanation of the whole rule (or macro) for a linguist unaccustomed to reading Apertium rules, written in Markdown and in plain non-technical language: what '
                          'words the pattern matches, what each part of the action does and why, what the output looks like, and how any macros/variables/lists it references contribute. Never wrap '
                          'a tag or category name in angle brackets (write 3s_POSS, not <3s_POSS>). The user content gives the full structure and style requirements.')

# Style requirements sent with every explain request. The explanation is rendered as Markdown in the preview pane, so the model is asked to use real formatting; the rest keeps the text friendly to
# a non-technical reader (no angle-bracket tags, and an opening walk-through of what the pattern's categories are actually defined to match, including lemma-pinned items and the fact that every
# cat-item's first tag is the word's grammatical category from FLEx).
EXPLAIN_STYLE_COMMON = (
    'Follow these style requirements for the explanation:\n'
    '- Write for a non-technical reader: plain language and no XML markup. The category, tag, variable, list, and macro names that appear in the rule are fine to use, but its structural vocabulary is not - never quote an element or attribute name or its value as part of the explanation (no clip, lit-tag, lit, part, pos, side, "lem", "whole", "tl", "sl", and the like). Describe what each piece accomplishes in plain words instead (see the action guidance below).\n'
    '- Never wrap a tag, category, attribute, or feature name in angle brackets: write 3s_POSS, not <3s_POSS>.\n'
    '- Format the explanation in Markdown (short headings, bold for category/tag/variable/macro names, bullet lists where they make things clearer). The Markdown will be rendered, so the formatting will show.\n')

EXPLAIN_STYLE_PATTERN = (
    '- Begin by explaining what the pattern matches, item by item: name each pattern item\'s category and spell out what that category is defined to match. The first tag of each cat-item is the '
    'word\'s grammatical category from FLEx, so describe it as the kind of word, with any remaining tags as tags the word carries - for example: "c_UPC matches verbs, prepositions, and adverbs '
    'that end with the UPC tag". Also mention any lemmas that are part of the category definition (a cat-item pinned to a specific lemma matches only that exact word).')

# Action-side style guidance: how to describe the action - the clips that fetch parts of the matched words and the literal tags that build the output word - in plain words instead of quoting the XML
# mechanics. This is the piece that keeps an explanation from reading like "clip part=\"lem\" pos=\"1\" side=\"tl\", which means ..."; it also asks for the output word to be described plainly rather than
# in Apertium's ^lemma<tag><tag>$ lexical-unit notation. Sent for both rule and macro explanations, since both build output from clips and literal tags.
EXPLAIN_STYLE_ACTION = (
    '- When you explain the action, translate each piece into plain words rather than naming the XML that expresses it. A clip fetches one part of a matched word: the "lem" part is the word\'s base '
    '(dictionary) form, an "a_gram_cat" part is its grammatical category, a "whole" part is the entire word with all of its tags, and any other part is the feature or affix set named after it; side "tl" '
    'means the matching target-language word and side "sl" the source-language word; a pos value N means the Nth word the pattern matched - refer to it as "item N", the word FLExTrans shows the user, not '
    'as "pos N", pos="N", or "position N". So a clip of the "lem" part, item 1, target side is simply "the base form of the matching target word". A literal tag just adds that tag to the word being built - '
    'say "adds the tag INF", not "a lit-tag INF". When a macro is called with a parameter, describe it as "with item N" (the interface\'s wording), not "with-param" or "parameter N".\n'
    '- When you describe what the output word looks like, name its base form and the tags it carries in plain words - for example "the target word\'s base form followed by the tags v, INF, and IND" - not in '
    'Apertium\'s lexical-unit notation with carets and angle brackets (do not write ^springa<v><INF><IND>$).\n')

_EXPLAIN_PROPERTIES = {
    'explanation': {'type': 'string', 'description': _LONG_EXPLANATION_DESC},
    'language': {'type': 'string', 'description': _LANGUAGE_DESC},
}

EXPLAIN_SCHEMA = {
    'type': 'object',
    'properties': _EXPLAIN_PROPERTIES,
    'required': ['explanation', 'language'],
    'propertyOrdering': ['explanation', 'language'],
}

STRICT_EXPLAIN_SCHEMA = {
    'type': 'object',
    'properties': _EXPLAIN_PROPERTIES,
    'required': ['explanation', 'language'],
    'additionalProperties': False,
}

# Task identifiers passed through Engine.generate to pick the schema set.
TASK_RULE = 'rule'
TASK_EXPLAIN = 'explain'

@dataclasses.dataclass
class RuleResult:
    '''The outcome of a generation attempt.'''

    ruleXml: str
    newDefs: list[str]
    explanation: str
    language: str
    valid: bool
    errors: str
    attempts: int

# ---------------------------------------------------------------------------
# Provider layer. Each provider knows how to build its SDK client and how to turn a system instruction + user prompt into the task's JSON object (a dict matching the rule or explain
# schema above, selected by the task argument). To add a provider, implement makeClient() and generate() and register it in PROVIDERS.
# ---------------------------------------------------------------------------

class AnthropicProvider:
    '''Anthropic Claude. There is no free tier - every model needs a paid key with credit on it. claude-opus-5-5 is the default (best rule quality, and cheaper than claude-opus-5);
    claude-sonnet-5-5 costs half as much per token and claude-haiku-5-5 far less again, at some cost in rule quality. Model IDs carry no date suffix. generate() below uses adaptive thinking,
    effort and structured outputs, which need a 4.6-or-newer model - claude-haiku-4-5 and the 4.5 models reject the effort setting, so they are not offered.'''

    name = 'anthropic'
    displayName = 'Anthropic Claude'
    defaultModel = 'claude-opus-5-5'
    models = ['claude-opus-5-5', 'claude-sonnet-5-5', 'claude-haiku-5-5', 'claude-opus-5']
    envVars = ('ANTHROPIC_API_KEY',)
    keyUrl = 'https://console.anthropic.com/settings/keys'
    keyPrefixes = ('sk-ant-',)

    def makeClient(self, apiKey: str):

        import anthropic

        return anthropic.Anthropic(api_key=apiKey)

    def generate(self, client, model: str, systemInstruction: str, userContent: str, task: str = TASK_RULE) -> dict:

        import json

        import anthropic

        # The JSON comes back through structured outputs (output_config format), not a forced tool call: claude-opus-5-5 and claude-sonnet-5-5 answer 400 to tool_choice 'tool' or 'any'.
        # Effort is set explicitly because claude-opus-5-5 and claude-haiku-5-5 default to 'medium', a step below what rule writing deserves; 'high' is the default on the other models anyway.
        schema = STRICT_RULE_SCHEMA if task == TASK_RULE else STRICT_EXPLAIN_SCHEMA
        outputConfig = {'effort': 'high', 'format': {'type': 'json_schema', 'schema': schema}}

        try:
            response = client.messages.create(
                model=model, max_tokens=MAX_TOKENS, thinking={'type': 'adaptive'}, output_config=outputConfig, system=[{'type': 'text', 'text': systemInstruction, 'cache_control': {'type': 'ephemeral'}}],
                messages=[{'role': 'user', 'content': userContent}], )

        except anthropic.RateLimitError as err:

            retryAfter = None
            retryHeader = getattr(getattr(err, 'response', None), 'headers', {}).get('retry-after')

            if retryHeader:

                try:
                    retryAfter = float(retryHeader)

                except ValueError:
                    pass

            raise RateLimitError(self.displayName, retryAfter)

        # Anthropic answers 404 for a model name it doesn't serve - typically one retired since the setting was chosen (or a paid model this key can't reach).
        except anthropic.NotFoundError:
            raise UnknownModelError(self.displayName, model)

        # 401 means Anthropic refused the key - often a key from another service pasted into the Anthropic prompt (#1683).
        except anthropic.AuthenticationError:
            raise InvalidApiKeyError(self.displayName)

        if response.stop_reason == 'refusal':
            raise RuntimeError('The model declined this request (stop_reason=refusal).')

        # The reply is thinking blocks (empty text by default) followed by the JSON in text blocks; join the text blocks in case the answer was split across more than one.
        payload = ''.join(block.text for block in response.content if block.type == 'text')

        if not payload:

            raise RuntimeError('The model returned nothing (stop_reason={reason}).'.format(reason=response.stop_reason))

        # Same rewrap as the other providers: name the provider/model and suggest the retry that usually fixes a malformed (e.g. max_tokens-truncated) reply, instead of a bare parse error.
        try:
            return json.loads(payload)

        except json.JSONDecodeError as err:

            raise RuntimeError('{provider} ({model}) returned a reply that is not valid JSON, so the result could not be read ({err}). This is usually a one-off glitch in the model output - try the same request again.'.format(provider=self.displayName, model=model, err=err))

class GeminiProvider:
    '''Google Gemini (the default provider). Default is gemini-3.8-flash, which is available on the free tier (with daily limits), as are the flash-lite models. The Pro models are the
    exception: gemini-3.1-pro-preview needs a billing-enabled (paid) key and returns a 429 with "limit: 0" on a free key. Override with the AIRulesModel setting. The 2.5 pair is no longer
    offered - Google shuts it down on 12/1/26 and reroutes its calls to the 3.x models.'''

    name = 'gemini'
    displayName = 'Google Gemini'
    defaultModel = 'gemini-3.8-flash'
    models = ['gemini-3.8-flash', 'gemini-3.5-flash-lite', 'gemini-3.1-flash-lite', 'gemini-3.1-pro-preview']
    envVars = ('GEMINI_API_KEY', 'GOOGLE_API_KEY')
    keyUrl = 'https://aistudio.google.com/apikey'
    keyPrefixes = ('AIza',)

    def makeClient(self, apiKey: str):

        from google import genai

        return genai.Client(api_key=apiKey)

    def generate(self, client, model: str, systemInstruction: str, userContent: str, task: str = TASK_RULE) -> dict:

        import json

        from google.genai import types, errors

        schema = RULE_SCHEMA if task == TASK_RULE else EXPLAIN_SCHEMA

        try:
            response = client.models.generate_content(
                model=model, contents=userContent, config=types.GenerateContentConfig(
                    system_instruction=systemInstruction, max_output_tokens=MAX_TOKENS, response_mime_type='application/json', response_schema=schema, ), )

        except errors.APIError as err:

            code = getattr(err, 'code', None)

            if code == 429:
                raise RateLimitError(self.displayName, parseRetryAfter(str(err)))

            # 404 means Gemini doesn't serve this model name for this key - a retired model still sitting in the AIRulesModel setting is the usual cause.
            if code == 404:
                raise UnknownModelError(self.displayName, model)

            # Gemini reports a bad key as a 400 whose text says "API key not valid" (reason API_KEY_INVALID) rather than as a 401, so check the text as well as the code.
            errText = str(err)

            if code == 401 or (code == 400 and ('API key not valid' in errText or 'API_KEY_INVALID' in errText)):
                raise InvalidApiKeyError(self.displayName)

            raise

        payload = getattr(response, 'text', None)

        if not payload:
            feedback = getattr(response, 'prompt_feedback', None)
            raise RuntimeError('The model returned nothing. {feedback}'.format(feedback=feedback or '(response was empty or blocked)'))

        # A truncated or malformed model reply surfaces here as a JSONDecodeError whose bare message ("Unterminated string starting at: line 2 column 15") tells the user nothing about where
        # it came from. Rewrap it so the message names the provider/model and says the practical thing: it's a one-off output glitch, and simply retrying the request usually works.
        try:
            return json.loads(payload)

        except json.JSONDecodeError as err:
            raise RuntimeError('{provider} ({model}) returned a reply that is not valid JSON, so the result could not be read ({err}). This is usually a one-off glitch in the model output - try the same request again.'.format(provider=self.displayName, model=model, err=err))

class OpenAIProvider:
    '''OpenAI (ChatGPT). Uses the chat completions API with a strict JSON-schema response format so the reply parses the same way as the other providers. There is no free tier, so a paid key
    is required. gpt-6-sol is the default (best rule quality) and gpt-6-luna the much cheaper alternative; the gpt-5.6 sol/terra/luna trio is still offered for now.'''

    name = 'openai'
    displayName = 'OpenAI ChatGPT'
    defaultModel = 'gpt-6-sol'
    models = ['gpt-6-sol', 'gpt-6-luna', 'gpt-5.6-sol', 'gpt-5.6-terra', 'gpt-5.6-luna']
    envVars = ('OPENAI_API_KEY',)
    keyUrl = 'https://platform.openai.com/api-keys'
    keyPrefixes = ('sk-',)

    def makeClient(self, apiKey: str):

        import openai

        return openai.OpenAI(api_key=apiKey)

    def generate(self, client, model: str, systemInstruction: str, userContent: str, task: str = TASK_RULE) -> dict:

        import json

        import openai

        if task == TASK_RULE:
            responseFormat = {'type': 'json_schema', 'json_schema': {'name': 'submit_rule', 'strict': True, 'schema': STRICT_RULE_SCHEMA}}
        else:
            responseFormat = {'type': 'json_schema', 'json_schema': {'name': 'submit_explanation', 'strict': True, 'schema': STRICT_EXPLAIN_SCHEMA}}

        try:
            response = client.chat.completions.create(
                model=model, max_completion_tokens=MAX_TOKENS, response_format=responseFormat,
                messages=[{'role': 'system', 'content': systemInstruction}, {'role': 'user', 'content': userContent}], )

        except openai.RateLimitError as err:
            raise RateLimitError(self.displayName, parseRetryAfter(str(err)))

        # OpenAI answers 404 (model_not_found) for a retired model name or one this key isn't entitled to.
        except openai.NotFoundError:
            raise UnknownModelError(self.displayName, model)

        # 401 (invalid_api_key) means OpenAI refused the key - often one from another service (#1683).
        except openai.AuthenticationError:
            raise InvalidApiKeyError(self.displayName)

        message = response.choices[0].message

        if getattr(message, 'refusal', None):
            raise RuntimeError('The model declined this request: ' + message.refusal)

        payload = message.content

        if not payload:
            raise RuntimeError('The model returned nothing (empty response).')

        # Same rewrap as the Gemini provider: name the provider/model and suggest the retry that usually fixes a malformed reply, instead of surfacing a bare JSON parse error.
        try:
            return json.loads(payload)

        except json.JSONDecodeError as err:
            raise RuntimeError('{provider} ({model}) returned a reply that is not valid JSON, so the result could not be read ({err}). This is usually a one-off glitch in the model output - try the same request again.'.format(provider=self.displayName, model=model, err=err))

# Registry of available providers, keyed by the config value. Gemini comes first because its free tier makes it the default; the Settings tool lists them in this order.
PROVIDERS = {
    GeminiProvider.name: GeminiProvider(), AnthropicProvider.name: AnthropicProvider(), OpenAIProvider.name: OpenAIProvider(), }

def findProvider(name: Optional[str]):
    '''Return the provider whose short name or display name matches `name` (case-insensitive), or None when the name is missing or unknown. The Settings tool stores the display name
    (e.g. "Google Gemini"), so both spellings are accepted.'''

    if not name:
        return None

    key = name.strip().lower()

    for provider in PROVIDERS.values():

        if key in (provider.name, provider.displayName.lower()):
            return provider

    return None

def getProvider(name: Optional[str] = None):
    '''Return the provider for `name`, falling back to the default when the name is missing or unknown.'''

    return findProvider(name) or PROVIDERS[DEFAULT_PROVIDER]

def findModelOwner(model: Optional[str]):
    '''Return the provider whose known-models list contains `model`, or None when no provider claims it. Used to reject a provider/model mismatch (e.g. a Claude model with the Gemini
    provider) while still allowing a hand-entered model that is newer than this release's lists.'''

    if not model:
        return None

    for provider in PROVIDERS.values():

        if model in provider.models:
            return provider

    return None

def guessKeyOwner(apiKey: Optional[str]):
    '''Return the provider whose keys start the way `apiKey` does (e.g. "AIza" for Gemini), or None when the key is empty or no provider's prefix matches. Only a hint for warning the user
    that they may have entered another service's key (#1683) - never a reason to refuse a key, since a provider may change its key format.'''

    if not apiKey:
        return None

    apiKey = apiKey.strip()
    bestProvider = None
    bestLength = 0

    # Take the longest matching prefix: an Anthropic key ("sk-ant-...") also starts with OpenAI's "sk-", and must be credited to Anthropic.
    for provider in PROVIDERS.values():

        for prefix in getattr(provider, 'keyPrefixes', ()):

            if apiKey.startswith(prefix) and len(prefix) > bestLength:

                bestProvider = provider
                bestLength = len(prefix)

    return bestProvider

# Per-provider API-key slots in the OS credential vault (Windows Credential Manager / macOS Keychain / Linux Secret Service). Each provider gets its own entry keyed by its short name,
# so the user can store a key for each provider and switching back to a provider keeps its key. Keys are never written to a project file.
KEYRING_SERVICE = 'FLExTrans'
KEYRING_USER_PREFIX = 'AIRulesApiKey'
# The pre-per-provider single slot (its name is the bare prefix). It is migrated to the active provider's slot on first read so an existing user doesn't have to re-enter their key.
LEGACY_KEYRING_USER = 'AIRulesApiKey'

def keyringUser(provider) -> str:
    '''The vault entry name for a provider's API key, e.g. "AIRulesApiKey:anthropic".'''

    return '{prefix}:{name}'.format(prefix=KEYRING_USER_PREFIX, name=provider.name)

def getStoredApiKey(provider) -> Optional[str]:
    '''Read the API key stored for `provider` from the OS credential vault. Returns None if none is stored, or if keyring / its backend is unavailable.'''

    try:
        import keyring

        key = keyring.get_password(KEYRING_SERVICE, keyringUser(provider))
        if key:
            return key

        # One-time migration: an existing user's key was stored in a single, provider-agnostic slot. Treat it as belonging to the provider being asked about now (their configured
        # provider) - move it into that provider's slot and delete the old one so it can't later be reused for a different provider.
        legacy = keyring.get_password(KEYRING_SERVICE, LEGACY_KEYRING_USER)

        if legacy:

            keyring.set_password(KEYRING_SERVICE, keyringUser(provider), legacy)

            try:
                keyring.delete_password(KEYRING_SERVICE, LEGACY_KEYRING_USER)

            except Exception:
                pass

            return legacy

        return None

    except Exception:
        return None

def setStoredApiKey(provider, apiKey: str) -> None:
    '''Store `provider`'s API key in the OS credential vault. Raises if keyring or its backend is unavailable (the caller reports it).'''

    import keyring
    keyring.set_password(KEYRING_SERVICE, keyringUser(provider), apiKey)

def resolveApiKey(provider) -> Optional[str]:
    '''Resolve `provider`'s API key: the OS credential vault wins (set via the in-app dialog), then the provider's env var(s) as a fallback, then None so the caller can prompt the user
    (BYOK). Keys are never read from or written to a project file.'''

    stored = getStoredApiKey(provider)
    if stored:
        return stored

    for var in provider.envVars:

        value = os.environ.get(var)
        if value:
            return value

    return None

class Engine:
    '''A provider + its client + the model to use. This is what flows through the generation calls, so the rest of the module is provider-agnostic.'''

    def __init__(self, provider, client, model: str):

        self.provider = provider
        self.client = client
        self.model = model

    def generate(self, systemInstruction: str, userContent: str, task: str = TASK_RULE) -> dict:

        # When debug logging is on, record exactly what goes out and what comes back (or the error), so we can diagnose bad generations on a user's machine.
        logPromptTraffic('PROMPT to {provider} ({model}, task={task})'.format(provider=self.provider.displayName, model=self.model, task=task), 'SYSTEM INSTRUCTION:\n' + systemInstruction + '\n\nUSER CONTENT:\n' + userContent)

        try:
            result = self.provider.generate(self.client, self.model, systemInstruction, userContent, task)

        except Exception as err:

            logPromptTraffic('ERROR from {provider}'.format(provider=self.provider.displayName), str(err))
            raise

        logPromptTraffic('RESPONSE from {provider}'.format(provider=self.provider.displayName), repr(result))
        return result

def buildEngine(providerName: Optional[str], apiKey: str, model: Optional[str] = None) -> Engine:
    '''Construct the Engine for the configured provider. `model` overrides the provider default when given (config setting). SDKs are imported lazily inside makeClient, so only the
    selected provider's SDK needs to be installed.'''

    provider = getProvider(providerName)
    client = provider.makeClient(apiKey)
    return Engine(provider, client, model or provider.defaultModel)

def parseTransferFile(transferPath: str):
    '''Parse the transfer file once and return its root element. A caller that needs several things out of the same file (the module's startup does both extractExistingDefs and
    getSampleRulesAndMacros) parses here once and passes the root to each, instead of every function re-reading and re-parsing the whole file. insert_comments keeps the file's XML
    comments in the tree so rule text round-trips faithfully.'''

    parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
    return ET.parse(transferPath, parser=parser).getroot()

def getSampleRulesAndMacros(transferPath: Optional[str] = None, ruleCount: int = 4, macroCount: int = 2, root=None) -> tuple:
    '''Pull the longest rules (up to `ruleCount`) and longest macros (up to `macroCount`) from the project's transfer file, to show the model the house style with the richest examples
    available. The slices naturally guard against files with fewer rules or no macros. Returns (rulesText, macrosText), each a blank-line-separated string ('' when none exist).
    Pass an already-parsed `root` to reuse a single parse (see parseTransferFile); otherwise `transferPath` is parsed here.'''

    if root is None:

        assert transferPath is not None, 'getSampleRulesAndMacros needs either a parsed root or a transferPath.'
        root = parseTransferFile(transferPath)

    # The shipped "Sample logic to copy and paste" reference rule and the m_sample reference macro are not project style, so they never serve as examples.
    ruleTexts = sorted((ET.tostring(r, encoding='unicode') for r in root.findall('.//rule') if r.get('comment', '') != SAMPLE_LOGIC_RULE_NAME), key=len, reverse=True)[:ruleCount]
    macroTexts = sorted((ET.tostring(m, encoding='unicode') for m in root.findall('.//def-macro') if m.get('n', '') not in SAMPLE_DEF_NAMES), key=len, reverse=True)[:macroCount]

    return '\n\n'.join(ruleTexts), '\n\n'.join(macroTexts)

def buildSystemInstruction(conventionsText: str, sampleRulesText: str, sampleMacrosText: str = '') -> str:
    '''Build the system instruction: the house conventions plus real example rules and macros from the project. The transfer.dtd is intentionally NOT included - the model already knows
    the Apertium transfer format, so the DTD is ~5k low-value tokens, and the validation-retry loop (well-formedness + apertium-preprocess-transfer) is the authoritative structural check.
    This prefix is identical across requests, so it caches well (Anthropic cache_control / Gemini implicit caching).'''

    text = conventionsText

    if sampleRulesText:
        text += '\n\nExample rules from this project, for style reference (these are the longest rules in the file; your rule can be much simpler):\n\n' + sampleRulesText

    if sampleMacrosText:
        text += '\n\nExample macros from this project, for style reference:\n\n' + sampleMacrosText

    return text

def capItemsForSummary(items: list) -> list:
    '''Return `items` for the prompt summary, capped at MAX_SUMMARY_ITEMS with a trailing "(… N more)" marker when it's longer, so one very large def-list/def-cat can't blow up the
    per-request prompt. The marker makes the truncation explicit (to the model, and in the prompt log) rather than silently dropping members.'''

    if len(items) <= MAX_SUMMARY_ITEMS:
        return items

    return items[:MAX_SUMMARY_ITEMS] + ['(… {n} more)'.format(n=len(items) - MAX_SUMMARY_ITEMS)]

def extractExistingDefs(transferPath: Optional[str] = None, root=None) -> dict:
    '''Read the transfer file and collect the names of definitions that already exist (so the model reuses them) plus the value sets of each attribute and the existing rule names.
    Returns a dict with both the raw data and a text summary suitable for dropping into the prompt. Pass an already-parsed `root` to reuse a single parse (see parseTransferFile);
    otherwise `transferPath` is parsed here.'''

    if root is None:

        assert transferPath is not None, 'extractExistingDefs needs either a parsed root or a transferPath.'
        root = parseTransferFile(transferPath)

    # For categories, gather the contents of each def-cat - the tags of every cat-item and, when a cat-item is lemma-specific, the lemma - so the model sees exactly what each category
    # matches (and which categories are pinned to a particular lemma) rather than only the names.
    catItems = {}

    for c in root.findall('.//def-cat'):

        items = []

        for it in c.findall('./cat-item'):

            tags = it.get('tags', '')
            lemma = it.get('lemma')
            items.append('{tags} (lemma {lemma})'.format(tags=tags, lemma=lemma) if lemma else tags)

        catItems[c.get('n', '')] = items

    cats = list(catItems.keys())
    variables = [v.get('n', '') for v in root.findall('.//def-var') if v.get('n', '') not in SAMPLE_DEF_NAMES]

    # For macros, keep the full XML of each one (keyed by name) as well as the name list: the macro picker in the dialog renders and edits macros from this map, and macros a rule calls (or the
    # user's request names) are pulled from it into the prompt so the model sees what a call-macro invocation actually does. The shipped m_sample reference macro is left out entirely (like the
    # sample rule), so it appears neither in the picker nor in anything sent to the AI.
    macroElems = [m for m in root.findall('.//def-macro') if m.get('n', '') not in SAMPLE_DEF_NAMES]
    macros = [m.get('n', '') for m in macroElems]
    macroXml = {m.get('n', ''): ET.tostring(m, encoding='unicode') for m in macroElems}

    # For attributes, gather the tag values too so the model knows which tags are legal for each attribute.
    attrs = {}

    for a in root.findall('.//def-attr'):

        if a.get('n', '') in SAMPLE_DEF_NAMES:
            continue

        attrs[a.get('n', '')] = sorted(i.get('tags', '') for i in a.findall('./attr-item'))

    # For lists, gather the contents of each def-list - the value of every list-item - so the model sees the actual members of each list, not only its name.
    listItems = {}

    for lst in root.findall('.//def-list'):

        if lst.get('n', '') in SAMPLE_DEF_NAMES:
            continue

        listItems[lst.get('n', '')] = [li.get('v', '') for li in lst.findall('./list-item')]

    lists = list(listItems.keys())

    # Gather the rules once: their comments (used as display names in the picker) and, keyed by comment, each rule's XML text. The dialog caches this map so clicking a rule in the
    # picker renders instantly instead of re-reading and re-parsing the whole transfer file on every selection. The shipped "Sample logic to copy and paste" reference rule is left out
    # entirely - it is not a real rule, so it appears neither in the picker nor in anything sent to the AI.
    rules = [r for r in root.findall('.//rule') if r.get('comment', '') != SAMPLE_LOGIC_RULE_NAME]
    ruleNames = [r.get('comment', '') for r in rules]
    ruleXml = {r.get('comment', ''): ET.tostring(r, encoding='unicode') for r in rules}

    # Build a text summary for the prompt.
    lines = []
    lines.append('Existing categories (def-cat) with the cat-item tags each one matches (a lemma in parentheses means that item is pinned to that specific lemma):')

    for name in sorted(catItems):
        lines.append('  {name}: {items}'.format(name=name, items='; '.join(capItemsForSummary(catItems[name])) or '(empty)'))

    lines.append('')
    lines.append('Existing attributes (def-attr) and their legal tag values:')

    for name in sorted(attrs):
        lines.append('  {name}: {values}'.format(name=name, values=', '.join(attrs[name])))

    lines.append('')
    lines.append('Existing lists (def-list) with their items:')

    if listItems:

        for name in sorted(listItems):
            lines.append('  {name}: {items}'.format(name=name, items=', '.join(capItemsForSummary(listItems[name])) or '(empty)'))

    else:
        lines.append('  (none)')

    lines.append('')
    lines.append('Existing variables (def-var): ' + (', '.join(variables) or '(none)'))
    lines.append('Existing macros (def-macro): ' + (', '.join(macros) or '(none)'))
    lines.append('')
    lines.append('Existing rule names (comment): ' + ', '.join(ruleNames))

    return {
        'cats': cats, 'catItems': catItems, 'attrs': attrs, 'variables': variables, 'lists': lists, 'listItems': listItems, 'macros': macros, 'macroXml': macroXml, 'ruleNames': ruleNames, 'ruleXml': ruleXml, 'summaryText': '\n'.join(lines), }

def getRuleXmlByComment(transferPath: str, comment: str, isMacro: bool = False) -> Optional[str]:
    '''Return the XML text of the rule (or, with `isMacro`, the def-macro) whose identifying attribute matches, or None. Rules are matched on their comment attribute, macros on their n.'''

    parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
    root = ET.parse(transferPath, parser=parser).getroot()

    tagName = 'def-macro' if isMacro else 'rule'
    matchAttr = 'n' if isMacro else 'comment'

    for elem in root.findall('.//' + tagName):

        if elem.get(matchAttr) == comment:
            return ET.tostring(elem, encoding='unicode')

    return None

def findCalledMacroNames(xmlText: str) -> list:
    '''The names of the macros a rule or macro fragment calls (its <call-macro n="..."/> elements), in document order without duplicates. Returns [] when the fragment can't be parsed -
    the validation loop reports the real XML error later.'''

    try:
        elem = ET.fromstring(xmlText, parser=ET.XMLParser(target=ET.TreeBuilder(insert_comments=True)))

    except ET.ParseError:
        return []

    names = []

    for call in elem.iter('call-macro'):

        name = call.get('n')

        if name and name not in names:
            names.append(name)

    return names

def collectCalledMacros(xmlText: str, macroXmlByName: dict, excludeNames=None) -> list:
    '''Collect, recursively, the names of every macro that `xmlText` (a rule or a macro) calls - including macros called by those macros in turn - in first-encountered order. Names in
    `excludeNames` (e.g. the macro being modified itself, whose XML is already in the prompt) and names with no definition in `macroXmlByName` are left out.'''

    seen = set(excludeNames or [])
    ordered = []
    queue = findCalledMacroNames(xmlText)

    while queue:

        name = queue.pop(0)

        if name in seen:
            continue

        seen.add(name)
        macroXml = macroXmlByName.get(name)

        if macroXml is None:
            continue

        ordered.append(name)
        queue.extend(findCalledMacroNames(macroXml))

    return ordered

# How a macro reference is spotted in the user's request text: any token following the macro naming convention - m_snake_case, or a bare lowercase-m prefix directly followed by a capitalized
# name (mCopyGender) - or an identifier-looking word right next to the word for "macro" (optionally skipping a filler word like "called"/"named" and an opening quote). The "macro" nouns and
# naming fillers, per UI language, live in UILanguages.MACRO_NOUNS / MACRO_NAMING_WORDS; the patterns are built from the union across all UI languages, since a description may be written in
# any of them regardless of the interface language currently chosen.
def wordAlternatives(wordsByLang: dict) -> str:
    '''Turn the per-language word lists into one regex alternation: the union of every language's words, longest first (so "macros" is tried before "macro"), each escaped, with the
    internal spaces of a multi-word phrase ("mit dem Namen") matching any whitespace.'''

    words = sorted({word for words in wordsByLang.values() for word in words}, key=len, reverse=True)
    return '|'.join(re.escape(word).replace(re.escape(' '), r'\s+') for word in words)

# A macro-name token: the m_snake_case form (m_ then word chars), or a bare lowercase m directly followed by a capital and more word chars (mCopyGender). The capital in the second form is
# what keeps it from matching ordinary m-words like "modify"/"move"/"make" (and it is deliberately case-sensitive - no re.IGNORECASE - so "Makro"/"Modify" don't match either).
MACRO_TOKEN_PATTERN = re.compile(r'\bm(?:_\w+|[A-Z]\w*)\b')
MACRO_AFTER_PATTERN = re.compile(r'\b(?:' + wordAlternatives(UILanguages.MACRO_NOUNS) + r')\s+(?:(?:' + wordAlternatives(UILanguages.MACRO_NAMING_WORDS) + r')\s+)?["\'«‘“]?([A-Za-z_][\w-]*)', re.IGNORECASE)
MACRO_BEFORE_PATTERN = re.compile(r'([A-Za-z_][\w-]*)["\'»’”]?\s+(?:' + wordAlternatives(UILanguages.MACRO_NOUNS) + r')\b', re.IGNORECASE)

# The function words that can sit next to "macro" in prose without being a macro name (union of every UI language's list; see UILanguages.MACRO_STOP_WORDS), lowercased for case-insensitive
# lookup. A word captured next to "macro" that is not one of these - and doesn't match an existing macro - is taken to be a mistyped macro name and reported, so "call the macro asldkjfsdf"
# is flagged while "the macro that copies gender" is not.
MACRO_STOP_WORDS = {word.lower() for words in UILanguages.MACRO_STOP_WORDS.values() for word in words}

def looksLikeMacroIdentifier(token: str) -> bool:
    '''Whether a word looks like an identifier (contains an underscore or a digit) rather than ordinary prose. An identifier-shaped token is treated as a macro name even when it isn't
    adjacent to the word "macro".'''

    return '_' in token or any(ch.isdigit() for ch in token)

def findMacroMentions(description: str, macroNames) -> tuple:
    '''Find the macros the user's request text refers to. Returns (foundNames, missingTokens): foundNames are existing macro names matched by some token in the text (partial and
    case-insensitive, in either direction - the token can be part of the name or the name part of the token), in the order encountered; missingTokens are tokens that name a macro but match
    no existing macro, so the caller can warn and not send the prompt until the user fixes the name.

    A token counts as naming a macro when it follows the naming convention (m_snake_case, or a bare lowercase m + capitalized name like mCopyGender - matched anywhere), or when it sits
    right next to the word "macro" (before or after it) and is neither a common function word (UILanguages.MACRO_STOP_WORDS - "the", "that", "for", …) nor too short to be a real name. This
    is what lets a plain typo like "call the macro asldkjfsdf" be reported as missing, while "the macro that copies gender" is left alone.'''

    found = []
    missing = []
    considered = set()

    def classify(token: str, definite: bool):
        '''Record one candidate token. `definite` is True for the unambiguous naming-convention forms (m_snake_case / mCamelCase, always a macro reference); otherwise the token was captured
        next to the word "macro" and only counts as a name when it isn't a stop word and is long enough (or identifier-shaped).'''

        key = token.lower()

        if key in considered:
            return

        considered.add(key)

        # A word captured next to "macro" that is a common function word or too short to be a name is prose, not a macro reference: drop it before matching. (This must precede the substring
        # match below - otherwise a tiny word like "the" would match a macro that merely contains it, e.g. "the" inside "m_o[the]r".) Convention-form tokens (definite) are always references.
        if not definite and (key in MACRO_STOP_WORDS or not (looksLikeMacroIdentifier(token) or len(token) >= 4)):
            return

        matches = [name for name in macroNames if key in name.lower() or name.lower() in key]

        if matches:

            for name in matches:

                if name not in found:
                    found.append(name)

            return

        missing.append(token)

    # m_ convention tokens first (unambiguous), then the words captured immediately after / before the word "macro".
    for match in MACRO_TOKEN_PATTERN.finditer(description):
        classify(match.group(0), definite=True)

    for pattern in (MACRO_AFTER_PATTERN, MACRO_BEFORE_PATTERN):

        for match in pattern.finditer(description):
            classify(match.group(1), definite=False)

    return found, missing

def buildUserContent(mode: str, description: str, defsSummary: str, projectData: str, currentRuleXml: Optional[str], explainLang: str = 'English', sourceData: str = '', targetData: str = '', isMacro: bool = False, macrosText: str = '') -> str:
    '''Assemble the volatile per-request part of the prompt: the project's real categories/features, the existing-definition summary, any interlinearized example data the user pasted
    (source and/or target side, tab-separated), any macro definitions to show for reference (`macrosText`: macros the rule calls or the request names), the current rule or macro (when
    modifying or explaining), and the user's request. `isMacro` switches the wording (and the requested output element) from a rule to a def-macro. For the explain mode there is no user
    request text, so `explainLang` names the language to answer in - either what the user typed in the Explanation-language box (e.g. "Spanish", "Swahili") or, when that is blank, the
    FLExTrans interface language.'''

    parts = []
    parts.append('PROJECT DATA (real categories, features, feature values, and affixes from the FLEx projects):')
    parts.append(projectData)
    parts.append('')
    parts.append('DEFINITIONS ALREADY IN THE TRANSFER FILE (reuse these; only create new ones when necessary):')
    parts.append(defsSummary)
    parts.append('')

    # Interlinearized example data the user pasted (typically copied out of FLEx). Real words, glosses, and morpheme breakdowns ground the rule/explanation in how the languages
    # actually behave, so include each side whenever it was given.
    if sourceData:

        parts.append('SOURCE LANGUAGE EXAMPLE DATA (interlinearized text supplied by the user; columns are tab-separated):')
        parts.append(sourceData)
        parts.append('')

    if targetData:

        parts.append('TARGET LANGUAGE EXAMPLE DATA (interlinearized text supplied by the user; columns are tab-separated):')
        parts.append(targetData)
        parts.append('')

    # The definitions of macros the rule/macro being worked on calls (recursively) or the user's request names, so the model sees what a call-macro invocation actually does instead of
    # guessing from the macro's name.
    if macrosText:

        parts.append('MACRO DEFINITIONS FOR REFERENCE (macros called by the rule/macro below, or named in the request):')
        parts.append(macrosText)
        parts.append('')

    if mode == 'explain' and currentRuleXml:

        if isMacro:

            parts.append('MODE: explain the following existing macro (a def-macro). Give a thorough plain-language explanation of the whole macro for someone unaccustomed to reading Apertium '
                         'rules: what the macro is for, what each parameter position stands for, what each part of its logic does and why, and how any variables/lists it references contribute. '
                         'Begin by explaining what the macro is for and what each parameter represents. Do not produce or modify any rule or macro.')
            parts.append(EXPLAIN_STYLE_COMMON)
            parts.append(EXPLAIN_STYLE_ACTION)
        else:

            parts.append('MODE: explain the following existing rule. Give a thorough plain-language explanation of the whole rule for someone unaccustomed to reading Apertium rules: what words '
                         'the pattern matches, what each part of the action does and why, what the output looks like, and how any macros/variables/lists it references contribute. Do not produce '
                         'or modify any rule.')
            parts.append(EXPLAIN_STYLE_COMMON)
            parts.append(EXPLAIN_STYLE_PATTERN)
            parts.append(EXPLAIN_STYLE_ACTION)

        parts.append('Write the explanation in {lang}. Also set the "language" field to that language\'s two-letter ISO 639-1 code.'.format(lang=explainLang))
        parts.append('MACRO TO EXPLAIN:' if isMacro else 'RULE TO EXPLAIN:')
        parts.append(currentRuleXml)
        return '\n'.join(parts)

    if mode == 'modify' and currentRuleXml:

        if isMacro:

            parts.append('MODE: modify the following existing macro (a def-macro). Keep its name (the n attribute) unless asked to rename it, and keep npar correct for its parameters. Return the '
                         'complete modified <def-macro> element in the rule_xml field.')
            parts.append('CURRENT MACRO:')
        else:

            parts.append('MODE: modify the following existing rule. Keep its comment unless asked to rename it.')
            parts.append('CURRENT RULE:')

        parts.append(currentRuleXml)

    elif isMacro:
        parts.append('MODE: create a new macro, not a rule: return exactly one <def-macro n="m_..."> element in the rule_xml field, with npar set to its number of parameters and a plain-language '
                     'description comment as its first child (as you would for a rule).')
    else:
        parts.append('MODE: create a new rule.')

    # Pin the language field to the request text below, right where it appears. Everything above (project data, examples, existing rules, macro definitions) is context and may be in any
    # language - e.g. a sample rule whose comments are in Spanish - and must not sway the detected language. Only the words the user typed under USER REQUEST decide the "language" code.
    parts.append('')
    parts.append('Set the "language" field to the ISO 639-1 code of the language you detect the USER REQUEST text below is written in - judged from that text alone, ignoring the language of anything above it. If you detect the USER REQUEST text is in Swahili, return "sw"; if in Hausa, return "ha"; and so on. Default to "en" if it is too short to tell.')
    parts.append('')
    parts.append('USER REQUEST:')
    parts.append(description)

    return '\n'.join(parts)

def generateRule(engine: Engine, systemInstruction: str, userContent: str, priorErrors: Optional[str] = None) -> tuple:
    '''Make one generation call through the engine and return (ruleXml, newDefs, explanation, language). On a validation retry the prior errors are appended so the model can fix them.'''

    text = userContent

    if priorErrors:
        text += ('\n\nYour previous rule failed validation with these errors. Fix them and resubmit:\n'
                 + priorErrors)

    data = engine.generate(systemInstruction, text, TASK_RULE)
    return data['rule_xml'], data.get('new_defs', []), data.get('explanation', ''), data.get('language', '')

def explainRule(engine: Engine, systemInstruction: str, userContent: str) -> tuple:
    '''Ask the provider for a thorough plain-language explanation of an existing rule (the explain task). Returns (explanation, language). No validation-retry loop - there is nothing
    to compile.'''

    data = engine.generate(systemInstruction, userContent, TASK_EXPLAIN)
    return data.get('explanation', ''), data.get('language', '')

def getSection(root: ET.Element, sectionName: str) -> ET.Element:
    '''Return a section element, matching CreateApertiumRules' section ordering assumption. The sample/real files already contain every section.'''

    elem = root.find(sectionName)

    if elem is None:
        elem = ET.SubElement(root, sectionName)

    return elem

def spliceIntoTemp(transferPath: str, ruleXml: str, newDefs: list[str], mode: str, targetComment: Optional[str], workDir: str, isMacro: bool = False) -> str:
    '''Insert the candidate rule (or, with `isMacro`, the candidate def-macro) and any new definitions into a copy of the transfer file, write it to workDir, and return the temp file path.
    For "modify" the rule with targetComment (for macros: the def-macro whose n is targetComment) is replaced; for "create" the element is appended to its section (specific-before-general
    placement is a later refinement).'''

    parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
    tree = ET.parse(transferPath, parser=parser)
    root = tree.getroot()

    # Add any new definitions to their proper sections.
    for defText in newDefs:

        defElem = ET.fromstring(defText)
        sectionName = DEF_TAG_TO_SECTION.get(defElem.tag)

        if sectionName is None:
            raise RuntimeError('The model returned an unsupported definition element: <{tag}>.'.format(tag=defElem.tag))

        section = getSection(root, sectionName)
        section.append(defElem)

    # Comment-preserving parse so the AI-authorship comment survives into the temp file. A rule lives in section-rules and is identified by its comment; a macro lives in
    # section-def-macros and is identified by its n attribute.
    ruleElem = ET.fromstring(ruleXml, parser=ET.XMLParser(target=ET.TreeBuilder(insert_comments=True)))
    tagName = 'def-macro' if isMacro else 'rule'
    matchAttr = 'n' if isMacro else 'comment'
    targetSection = getSection(root, 'section-def-macros' if isMacro else 'section-rules')

    if mode == 'modify' and targetComment is not None:

        replaced = False

        for i, node in enumerate(list(targetSection)):

            if node.tag == tagName and node.get(matchAttr) == targetComment:

                targetSection.remove(node)
                targetSection.insert(i, ruleElem)
                replaced = True
                break

        if not replaced:
            targetSection.append(ruleElem)
    else:
        targetSection.append(ruleElem)

    tempPath = os.path.join(workDir, 'candidate_transfer.t1x')

    with open(tempPath, 'wb') as fout:

        fout.write('<?xml version="1.0" encoding="utf-8"?>\n'.encode('utf-8'))
        fout.write('<!DOCTYPE transfer PUBLIC "-//XMLmind//DTD transfer//EN" "transfer.dtd">\n'.encode('utf-8'))
        tree.write(fout, encoding='utf-8', xml_declaration=False)

    return tempPath

def validateFile(tempPath: str, compilerExe: Optional[str] = None) -> tuple:
    '''Validate the spliced file. Uses the standard-library parser for a well-formedness check (no third-party dependency) and, when a compiler executable is present, runs
    apertium-preprocess-transfer, which parses against the transfer grammar and is the authoritative structural check. apertium-preprocess-transfer does not need the DTD present (the
    file's DOCTYPE references transfer.dtd but the compiler resolves the grammar itself), so none is written beside the temp file. Returns (ok, errorText).'''

    errors = []

    # Well-formedness via the standard library (expat is non-validating, so this catches malformed XML but not DTD-structure errors; the compiler below covers structure).
    try:
        ET.parse(tempPath)

    except ET.ParseError as e:
        errors.append('XML is not well-formed: ' + str(e))

    # Authoritative structural pass with the bundled Apertium compiler. It exits non-zero only on real errors; it also emits warnings (e.g. "same pattern ... Skipping") to stderr with
    # a zero exit, so gate failure on the return code, not on stderr being non-empty. CREATE_NO_WINDOW because FLExTrans runs under pyw, which has no console, so Windows would
    # otherwise open a console window for the compiler that can flash on screen.
    if compilerExe and os.path.isfile(compilerExe):

        result = subprocess.run([compilerExe, tempPath, os.path.join(os.path.dirname(tempPath), 'candidate.t1x.bin')], capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
        stderr = result.stderr.decode('utf-8', errors='replace').strip()

        if result.returncode != 0:
            errors.append('apertium-preprocess-transfer failed:')
            errors.append('  ' + stderr)

    return (len(errors) == 0, '\n'.join(errors))

def isWellFormed(ruleXml: str) -> bool:
    '''Whether a candidate rule/macro parses at all. The model can stop part-way through an element, and everything downstream of generation parses what it is handed - the preview
    renderer, spliceIntoTemp behind Open-in-XXE, applyRule - so callers ask this once before passing a candidate on, instead of each of them catching ParseError separately. An
    unparseable candidate is still returned by generateValidatedRule (as an invalid RuleResult) so the caller can report it; it just must not be handed to anything that parses.'''

    try:
        ET.fromstring(ruleXml or '')

    except ET.ParseError:
        return False

    return True

def friendlyValidationSummary(errors: str) -> str:
    '''Turn the raw validation error text (expat's "mismatched tag: line N, column M", the compiler's diagnostics) into one plain-language sentence an ordinary user can act on. The raw
    text is still shown separately (behind a "Show Details" button in the dialog) for bug reports and power users; this is just the lead-in that says, in non-technical words, what went wrong.
    Returns English here so AIRules stays Qt-free; the dialog wraps the equivalent localized sentences with QCoreApplication.translate and only falls back to this when it has no match.'''

    text = errors or ''

    # expat says "unclosed token" when the document simply stops part-way through an element. For us that means the model's answer was cut off, not that it mis-nested anything - a
    # different thing to tell the user, and it needs a different next step, so it is matched before the general well-formedness case below.
    if 'unclosed token' in text:
        return "The AI's answer was cut off before the rule was finished, so FLExTrans couldn't use it."

    # A well-formedness failure means the AI's XML tags did not match up (an opened element never closed, or closed in the wrong order) - the "mismatched tag" the user was baffled by.
    if 'XML is not well-formed' in text:
        return "The AI's rule wasn't put together correctly - its XML tags didn't match up - so FLExTrans couldn't use it."

    # A structural failure means the XML parsed fine but didn't fit the Apertium transfer-rule grammar (a piece in the wrong place, an unknown attribute, and the like).
    if 'apertium-preprocess-transfer failed' in text:
        return "The AI's rule didn't fit the transfer-rule format FLExTrans requires, so it couldn't be used."

    # Anything else (empty or unrecognized): a plain, catch-all statement.
    return "The AI couldn't build a valid rule from this request."

# The authorship-stamp sentences, as whole sentences with a single {when} placeholder for the date/time. Being complete sentences (rather than a verb interpolated into a fixed frame)
# they translate cleanly to languages with different word order or date placement. English defaults; the caller passes localized versions (built with QCoreApplication.translate) so
# AIRules itself stays Qt-free and usable standalone.
DEFAULT_AUTHORSHIP_COMMENTS = {
    'added':         'The AI Assistant added this rule on {when}.',
    'modified':      'The AI Assistant modified this rule on {when}.',
    'addedMacro':    'The AI Assistant added this macro on {when}.',
    'modifiedMacro': 'The AI Assistant modified this macro on {when}.',
}

def markAuthorship(ruleXml: str, mode: str, now: datetime.datetime, authorshipComments: Optional[dict] = None, whenStr: Optional[str] = None, isMacro: bool = False, priorRuleXml: Optional[str] = None) -> str:
    '''Prepend an XML comment to the <rule> (or def-macro) recording that the AI Assistant added or modified it, and when. Placed as the element's first child so it travels with it and
    shows in the preview. `authorshipComments` maps 'added'/'modified' (and, for macros, 'addedMacro'/'modifiedMacro') to a whole localized sentence containing "{when}"; missing keys fall
    back to English. `whenStr` is the date/time text, already localized to the interface language by the Qt-side caller; when omitted, a plain English date is used so AIRules stays usable
    standalone. In modify mode `priorRuleXml` is the rule as it stood on disk before this edit; its leading authorship comments are carried over so each modification keeps a running
    history (newest first) instead of replacing the previous stamp. Returns the original text unchanged if it can't be parsed (validation will then report the real XML error).'''

    templates = authorshipComments or DEFAULT_AUTHORSHIP_COMMENTS
    key = ('modified' if mode == 'modify' else 'added') + ('Macro' if isMacro else '')
    template = templates.get(key) or DEFAULT_AUTHORSHIP_COMMENTS[key]

    # Prefer the caller's locale-formatted date/time. The standalone fallback is a plain English date like "July 3, 2026 14:42" with a non-zero-padded day (cross-platform).
    # No space padding around the sentence: the house comment style is <!--like this-->, and the padding was showing up as a stray leading space when the comment is displayed.
    when = whenStr or (now.strftime('%B ') + str(now.day) + now.strftime(', %Y %H:%M'))
    text = template.format(when=when)

    parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))

    try:
        elem = ET.fromstring(ruleXml, parser=parser)

    except ET.ParseError:
        return ruleXml

    # In modify mode, build up the authorship history from the rule as it was on disk rather than trusting the AI to have echoed the old stamp back. First drop any leading comments the
    # AI happened to include on its returned rule, so the carried-over history is authoritative and nothing gets duplicated; then collect the prior rule's own leading comments (the stamps
    # from when it was added and any earlier modifications, already ordered newest first).
    priorComments = []

    if mode == 'modify' and priorRuleXml:

        while len(elem) and elem[0].tag is ET.Comment:
            elem.remove(elem[0])

        try:
            priorElem = ET.fromstring(priorRuleXml, parser=ET.XMLParser(target=ET.TreeBuilder(insert_comments=True)))

        except ET.ParseError:
            priorElem = None

        if priorElem is not None:

            for child in list(priorElem):

                if child.tag is ET.Comment:
                    priorComments.append(child)

                else:
                    break

    # The new stamp goes on top, then the carried-over history beneath it (each earlier modification prepended its own stamp, so the list is already newest first). cast() because the
    # stdlib stubs type ET.Comment's return oddly; at runtime it is a normal comment element.
    elem.insert(0, cast(ET.Element, ET.Comment(text)))

    for offset, priorComment in enumerate(priorComments, start=1):
        elem.insert(offset, priorComment)

    return ET.tostring(elem, encoding='unicode')

def generateValidatedRule(engine: Engine, systemInstruction: str, userContent: str, transferPath: str, mode: str, targetComment: Optional[str], compilerExe: Optional[str] = None, authorshipComments: Optional[dict] = None, whenStr: Optional[str] = None, isMacro: bool = False) -> RuleResult:
    '''The core loop: generate a rule (or, with `isMacro`, a def-macro), splice it into a temp copy, validate, and retry with the errors fed back up to MAX_VALIDATION_ATTEMPTS times.
    Returns the last candidate either way; the caller inspects .valid. `authorshipComments` and `whenStr` are passed to markAuthorship for the localized authorship stamp.'''

    priorErrors = None
    lastRule, lastDefs, lastExpl, lastLang, lastErrors = '', [], '', 'en', ''

    # For a modification, read the rule/macro as it stands on disk so markAuthorship can carry its existing authorship comments forward into a running history rather than replacing them.
    priorRuleXml = getRuleXmlByComment(transferPath, targetComment, isMacro) if mode == 'modify' and targetComment is not None else None

    workDir = tempfile.mkdtemp(prefix='airules_')

    # Remove the scratch directory once we're done with it however we leave (success, exhausted attempts, or an exception). The returned RuleResult holds only strings, so nothing here
    # needs to outlive the call - unlike the Open-in-XXE temp file, which the dialog cleans up on close.
    try:

        for attempt in range(1, MAX_VALIDATION_ATTEMPTS + 1):

            lastRule, lastDefs, lastExpl, lastLang = generateRule(engine, systemInstruction, userContent, priorErrors)
            lastRule = markAuthorship(lastRule, mode, datetime.datetime.now(), authorshipComments, whenStr, isMacro, priorRuleXml)

            # A model can stop part-way through an element, leaving XML no parser will take, and spliceIntoTemp is the first thing to try parsing it. That is a bad answer, not a bug, so it
            # belongs in this loop with every other bad answer: phrase it exactly as validateFile phrases a well-formedness failure, feed it back, and let the model try again. Letting it
            # escape instead put raw expat text ("unclosed token: line 1, column 1720") in front of the user in a bare error box, with no retry and no plain-language explanation.
            # markAuthorship already returns such a rule unchanged for this reason; this is the other half of that arrangement.
            try:
                tempPath = spliceIntoTemp(transferPath, lastRule, lastDefs, mode, targetComment, workDir, isMacro)

            except ET.ParseError as parseErr:

                lastErrors = 'XML is not well-formed: ' + str(parseErr)
                priorErrors = lastErrors
                continue

            ok, lastErrors = validateFile(tempPath, compilerExe)

            if ok:
                return RuleResult(lastRule, lastDefs, lastExpl, lastLang, True, '', attempt)

            priorErrors = lastErrors

        return RuleResult(lastRule, lastDefs, lastExpl, lastLang, False, lastErrors, MAX_VALIDATION_ATTEMPTS)

    finally:
        shutil.rmtree(workDir, ignore_errors=True)

def insertBefore(text: str, marker: str, insertion: str) -> str:
    '''Insert `insertion` (plus a newline) immediately before the first occurrence of `marker` in `text`.'''

    idx = text.find(marker)

    if idx == -1:
        raise RuntimeError('Could not find {marker} in the transfer file.'.format(marker=marker))

    return text[:idx] + insertion + '\n' + text[idx:]

def applyRule(transferPath: str, result: RuleResult, mode: str, targetComment: Optional[str], isMacro: bool = False) -> str:
    '''Write the approved rule (or, with `isMacro`, the approved def-macro) into the real transfer file after backing it up.

    Uses surgical text insertion/replacement so the rest of the file is preserved byte-for-byte (XXE re-lays-out the touched rule on next open) rather than reserializing the whole
    tree and reformatting every rule. Returns the path of the backup, which goes in the rule file history folder; raises without touching the transfer file if that backup can't be made.'''

    with open(transferPath, encoding='utf-8') as fin:
        text = fin.read()

    # The backup goes in the one rule file history folder that every other rule-changing tool saves into, not as a .bak beside the rules file. Only the main rules file is saved, since this tool
    # never writes the interchunk or postchunk file. A backup that can't be made is fatal here: the file about to be overwritten is exactly what the backup protects, so refuse rather than write.
    backupPath, errorMsg = RuleFileHistory.saveHistoryCopy(transferPath, RuleFileHistory.TAG_BEFORE_AI_CHANGES)

    if not backupPath:

        raise RuntimeError('The transfer file could not be backed up ({errorText}), so the rule was not written.'.format(errorText=errorMsg))

    ruleText = result.ruleXml.strip()
    tagName = 'def-macro' if isMacro else 'rule'
    matchAttr = 'n' if isMacro else 'comment'

    # Place the rule/macro itself first, while `text` still matches the file on disk byte-for-byte: the modify path pairs a parse of the on-disk file with raw-text spans, so the spans
    # must be computed before the new definitions below are inserted (an inserted def-macro would otherwise throw the macro spans off against the parse). The new definitions follow.
    if mode == 'modify' and targetComment:

        # Decide which rule/macro to replace with a real XML parse, so the match is robust to XML-escaped characters (&, <, >, quotes) in the identifying attribute and to either quote
        # style - a raw-text regex on comment="X" could silently miss (and then append a duplicate). These elements don't nest and appear only in their own section, so the i-th raw-text
        # span is the i-th element in the parsed tree; we replace that span in place (plain string slice, so backslashes in the rule text aren't treated as regex replacements), keeping the
        # rest of the file byte-for-byte and the element in its original position.
        parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
        elems = ET.parse(transferPath, parser=parser).getroot().findall('.//' + tagName)
        elemIndex = next((i for i, e in enumerate(elems) if e.get(matchAttr) == targetComment), None)

        spans = list(re.finditer(r'<' + tagName + r'\b[\s\S]*?</' + tagName + r'\s*>', text))

        # If the target isn't found, or the raw-text spans don't line up one-to-one with the parsed elements (e.g. a stray "<rule" inside a comment threw the count off), refuse to
        # guess: writing a duplicate or clobbering the wrong element is worse than stopping. The backup is already made and the user can place the rule by hand via Open in XXE.
        if elemIndex is None or len(spans) != len(elems):
            raise RuntimeError('Could not safely locate the {kind} "{comment}" to replace it, so the rule file was left unchanged (a backup was made at {backup}). Use "Open a Temporary Version in XXE" to place the {kind} manually.'.format(kind='macro' if isMacro else 'rule', comment=targetComment, backup=os.path.basename(backupPath)))

        span = spans[elemIndex]
        text = text[:span.start()] + ruleText + text[span.end():]
    else:
        text = insertBefore(text, '</section-def-macros' if isMacro else '</section-rules', ruleText)

    # Insert any new definitions before their section's closing tag.
    for defText in result.newDefs:

        defElem = ET.fromstring(defText)
        sectionClose = '</' + DEF_TAG_TO_SECTION[defElem.tag]
        text = insertBefore(text, sectionClose, defText.strip())

    with open(transferPath, 'w', encoding='utf-8') as fout:
        fout.write(text)

    return backupPath
