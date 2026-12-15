#
#   test_AIRules_providers
#
#   Unit tests for the three provider adapters in AIRules (AnthropicProvider, GeminiProvider,
#   OpenAIProvider). Each provider's generate() imports its SDK lazily and calls the SDK
#   client, so these tests inject a fake SDK module into sys.modules and pass a hand-built fake
#   client - exercising the request-shaping, the JSON extraction, the refusal and
#   empty-response handling, and the 429 -> RateLimitError translation, without any real SDK,
#   network call, or API key.
#
import unittest
import sys
import os
from types import SimpleNamespace, ModuleType
from unittest import mock

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../Lib')))

import AIRules

# ---------------------------------------------------------------------------
# Anthropic
# ---------------------------------------------------------------------------

def makeFakeAnthropic():
    '''A stand-in `anthropic` module exposing the error classes generate()'s except clauses reference: RateLimitError, NotFoundError and AuthenticationError.'''

    class RateLimitError(Exception):

        def __init__(self, *args, response=None, **kw):
            super().__init__(*args)
            self.response = response

    class NotFoundError(Exception):
        pass

    class AuthenticationError(Exception):
        pass

    return SimpleNamespace(RateLimitError=RateLimitError, NotFoundError=NotFoundError, AuthenticationError=AuthenticationError)

def anthropicClient(response=None, exc=None):
    '''Fake anthropic client whose messages.create returns `response` or raises `exc`.'''

    def create(**kwargs):

        if exc:
            raise exc

        return response

    return SimpleNamespace(messages=SimpleNamespace(create=create))

class TestAnthropicProvider(unittest.TestCase):

    def setUp(self):

        self.fake = makeFakeAnthropic()
        patcher = mock.patch.dict(sys.modules, {'anthropic': self.fake})
        patcher.start()
        self.addCleanup(patcher.stop)

        self.provider = AIRules.AnthropicProvider()

    def test_parses_json_text_after_thinking(self):

        # A real reply starts with a thinking block (empty text by default) before the JSON text block; only the text blocks are the answer.
        thinking = SimpleNamespace(type='thinking', thinking='')
        text = SimpleNamespace(type='text', text='{"rule_xml": "RX", "new_defs": []}')
        response = SimpleNamespace(stop_reason='end_turn', content=[thinking, text])
        client = anthropicClient(response=response)

        result = self.provider.generate(client, 'claude-x', 'SYS', 'USER', AIRules.TASK_RULE)

        self.assertEqual(result, {'rule_xml': 'RX', 'new_defs': []})

    def test_request_uses_structured_output_not_forced_tool(self):

        # claude-opus-5-5 and claude-sonnet-5-5 answer 400 to a forced tool_choice, so the request must carry the schema in output_config and send no tools at all.
        captured = {}

        def create(**kwargs):

            captured.update(kwargs)
            return SimpleNamespace(stop_reason='end_turn', content=[SimpleNamespace(type='text', text='{"explanation": "E", "language": "en"}')])

        client = SimpleNamespace(messages=SimpleNamespace(create=create))

        result = self.provider.generate(client, 'claude-x', 'SYS', 'USER', AIRules.TASK_EXPLAIN)

        self.assertEqual(result['explanation'], 'E')
        self.assertNotIn('tool_choice', captured)
        self.assertNotIn('tools', captured)
        self.assertEqual(captured['output_config']['format']['schema'], AIRules.STRICT_EXPLAIN_SCHEMA)
        self.assertEqual(captured['output_config']['effort'], 'high')

    def test_malformed_json_reply_names_provider_and_suggests_retry(self):

        response = SimpleNamespace(stop_reason='max_tokens', content=[SimpleNamespace(type='text', text='{"rule_xml": "unterminated')])
        client = anthropicClient(response=response)

        with self.assertRaises(RuntimeError) as ctx:
            self.provider.generate(client, 'claude-x', 'SYS', 'USER')

        message = str(ctx.exception)
        self.assertIn('Anthropic Claude', message)
        self.assertIn('try the same request again', message)

    def test_refusal_raises(self):

        response = SimpleNamespace(stop_reason='refusal', content=[])
        client = anthropicClient(response=response)

        with self.assertRaises(RuntimeError):
            self.provider.generate(client, 'claude-x', 'SYS', 'USER')

    def test_no_text_raises(self):

        block = SimpleNamespace(type='thinking', thinking='')
        response = SimpleNamespace(stop_reason='end_turn', content=[block])
        client = anthropicClient(response=response)

        with self.assertRaises(RuntimeError):
            self.provider.generate(client, 'claude-x', 'SYS', 'USER')

    def test_rate_limit_with_retry_header(self):

        err = self.fake.RateLimitError('rate limited', response=SimpleNamespace(headers={'retry-after': '15'}))
        client = anthropicClient(exc=err)

        with self.assertRaises(AIRules.RateLimitError) as ctx:
            self.provider.generate(client, 'claude-x', 'SYS', 'USER')

        self.assertEqual(ctx.exception.retryAfter, 15.0)
        self.assertEqual(ctx.exception.providerDisplay, self.provider.displayName)

    def test_not_found_becomes_unknown_model_error(self):

        # Anthropic answers 404 for a model name it doesn't serve - usually one retired since the AIRulesModel setting was chosen. The name has to survive into the error so the dialog can say
        # which model is missing rather than showing the SDK's raw text.
        client = anthropicClient(exc=self.fake.NotFoundError('model: claude-retired-1'))

        with self.assertRaises(AIRules.UnknownModelError) as ctx:
            self.provider.generate(client, 'claude-retired-1', 'SYS', 'USER')

        self.assertEqual(ctx.exception.model, 'claude-retired-1')
        self.assertEqual(ctx.exception.providerDisplay, 'Anthropic Claude')

    def test_authentication_error_becomes_invalid_api_key_error(self):

        # A 401 - e.g. a Gemini key pasted into the Anthropic prompt (#1683) - must arrive as InvalidApiKeyError so the dialog can point at the provider/model settings.
        client = anthropicClient(exc=self.fake.AuthenticationError('invalid x-api-key'))

        with self.assertRaises(AIRules.InvalidApiKeyError) as ctx:
            self.provider.generate(client, 'claude-x', 'SYS', 'USER')

        self.assertEqual(ctx.exception.providerDisplay, 'Anthropic Claude')

    def test_rate_limit_with_bad_retry_header(self):

        err = self.fake.RateLimitError('rate limited', response=SimpleNamespace(headers={'retry-after': 'soon'}))
        client = anthropicClient(exc=err)

        with self.assertRaises(AIRules.RateLimitError) as ctx:
            self.provider.generate(client, 'claude-x', 'SYS', 'USER')

        self.assertIsNone(ctx.exception.retryAfter)

# ---------------------------------------------------------------------------
# Gemini
# ---------------------------------------------------------------------------

def installFakeGemini(testcase):
    '''Install fake `google` / `google.genai` modules (with types + errors) for the duration of the test. Returns the APIError class the tests raise.'''

    class APIError(Exception):

        def __init__(self, message, code=None):
            super().__init__(message)
            self.code = code

    googleMod = ModuleType('google')
    genaiMod = ModuleType('google.genai')
    genaiMod.types = SimpleNamespace(GenerateContentConfig=lambda **kw: SimpleNamespace(**kw))
    genaiMod.errors = SimpleNamespace(APIError=APIError)
    googleMod.genai = genaiMod

    patcher = mock.patch.dict(sys.modules, {'google': googleMod, 'google.genai': genaiMod})
    patcher.start()
    testcase.addCleanup(patcher.stop)
    return APIError

def geminiClient(response=None, exc=None):

    def generate_content(**kwargs):

        if exc:
            raise exc

        return response

    return SimpleNamespace(models=SimpleNamespace(generate_content=generate_content))

class TestGeminiProvider(unittest.TestCase):

    def setUp(self):

        self.APIError = installFakeGemini(self)
        self.provider = AIRules.GeminiProvider()

    def test_parses_json_text(self):

        response = SimpleNamespace(text='{"rule_xml": "RX", "explanation": "E"}', prompt_feedback=None)
        client = geminiClient(response=response)

        result = self.provider.generate(client, 'gemini-x', 'SYS', 'USER', AIRules.TASK_RULE)

        self.assertEqual(result, {'rule_xml': 'RX', 'explanation': 'E'})

    def test_empty_response_raises(self):

        response = SimpleNamespace(text='', prompt_feedback='blocked: safety')
        client = geminiClient(response=response)

        with self.assertRaises(RuntimeError) as ctx:
            self.provider.generate(client, 'gemini-x', 'SYS', 'USER')

        self.assertIn('blocked: safety', str(ctx.exception))

    def test_429_becomes_rate_limit_error(self):

        err = self.APIError('Quota exceeded, retry in 12s', code=429)
        client = geminiClient(exc=err)

        with self.assertRaises(AIRules.RateLimitError) as ctx:
            self.provider.generate(client, 'gemini-x', 'SYS', 'USER')

        self.assertEqual(ctx.exception.retryAfter, 12.0)

    def test_404_becomes_unknown_model_error(self):

        err = self.APIError('models/gemini-retired-1 is not found', code=404)
        client = geminiClient(exc=err)

        with self.assertRaises(AIRules.UnknownModelError) as ctx:
            self.provider.generate(client, 'gemini-retired-1', 'SYS', 'USER')

        self.assertEqual(ctx.exception.model, 'gemini-retired-1')
        self.assertEqual(ctx.exception.providerDisplay, 'Google Gemini')

    def test_bad_key_400_becomes_invalid_api_key_error(self):

        # Gemini reports a bad key as a 400 with "API key not valid" in the text, not as a 401.
        err = self.APIError('400 INVALID_ARGUMENT. API key not valid. Please pass a valid API key. reason: API_KEY_INVALID', code=400)
        client = geminiClient(exc=err)

        with self.assertRaises(AIRules.InvalidApiKeyError) as ctx:
            self.provider.generate(client, 'gemini-x', 'SYS', 'USER')

        self.assertEqual(ctx.exception.providerDisplay, 'Google Gemini')

    def test_other_400_propagates(self):

        # A 400 that isn't about the key (e.g. a bad request field) must not be misreported as a key problem.
        err = self.APIError('400 INVALID_ARGUMENT. Request contains an invalid argument.', code=400)
        client = geminiClient(exc=err)

        with self.assertRaises(self.APIError):
            self.provider.generate(client, 'gemini-x', 'SYS', 'USER')

    def test_malformed_json_reply_names_provider_and_suggests_retry(self):

        # A truncated reply (e.g. an unterminated string) must not surface as a bare JSON parse error - the message should say who produced it and that retrying usually works.
        response = SimpleNamespace(text='{"rule_xml": "unterminated', prompt_feedback=None)
        client = geminiClient(response=response)

        with self.assertRaises(RuntimeError) as ctx:
            self.provider.generate(client, 'gemini-x', 'SYS', 'USER')

        message = str(ctx.exception)
        self.assertIn('Google Gemini', message)
        self.assertIn('gemini-x', message)
        self.assertIn('try the same request again', message)

    def test_other_api_error_propagates(self):

        err = self.APIError('Internal error', code=500)
        client = geminiClient(exc=err)

        with self.assertRaises(self.APIError):
            self.provider.generate(client, 'gemini-x', 'SYS', 'USER')

# ---------------------------------------------------------------------------
# OpenAI
# ---------------------------------------------------------------------------

def makeFakeOpenAI():

    class RateLimitError(Exception):
        pass

    class NotFoundError(Exception):
        pass

    class AuthenticationError(Exception):
        pass

    class OpenAI:  # referenced by makeClient, not by generate; present for completeness
        def __init__(self, api_key=None):
            self.api_key = api_key

    return SimpleNamespace(RateLimitError=RateLimitError, NotFoundError=NotFoundError, AuthenticationError=AuthenticationError, OpenAI=OpenAI)

def openaiClient(message=None, exc=None):

    def create(**kwargs):

        if exc:
            raise exc

        return SimpleNamespace(choices=[SimpleNamespace(message=message)])

    return SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))

class TestOpenAIProvider(unittest.TestCase):

    def setUp(self):

        self.fake = makeFakeOpenAI()
        patcher = mock.patch.dict(sys.modules, {'openai': self.fake})
        patcher.start()
        self.addCleanup(patcher.stop)

        self.provider = AIRules.OpenAIProvider()

    def test_parses_json_content(self):

        message = SimpleNamespace(refusal=None, content='{"rule_xml": "RX"}')
        client = openaiClient(message=message)

        result = self.provider.generate(client, 'gpt-x', 'SYS', 'USER', AIRules.TASK_RULE)

        self.assertEqual(result, {'rule_xml': 'RX'})

    def test_refusal_raises(self):

        message = SimpleNamespace(refusal='I cannot help with that', content=None)
        client = openaiClient(message=message)

        with self.assertRaises(RuntimeError) as ctx:
            self.provider.generate(client, 'gpt-x', 'SYS', 'USER')

        self.assertIn('cannot help', str(ctx.exception))

    def test_empty_content_raises(self):

        message = SimpleNamespace(refusal=None, content='')
        client = openaiClient(message=message)

        with self.assertRaises(RuntimeError):
            self.provider.generate(client, 'gpt-x', 'SYS', 'USER')

    def test_rate_limit_becomes_rate_limit_error(self):

        client = openaiClient(exc=self.fake.RateLimitError('slow down, retry in 8s'))

        with self.assertRaises(AIRules.RateLimitError) as ctx:
            self.provider.generate(client, 'gpt-x', 'SYS', 'USER')

        self.assertEqual(ctx.exception.retryAfter, 8.0)

    def test_not_found_becomes_unknown_model_error(self):

        client = openaiClient(exc=self.fake.NotFoundError('The model `gpt-retired-1` does not exist'))

        with self.assertRaises(AIRules.UnknownModelError) as ctx:
            self.provider.generate(client, 'gpt-retired-1', 'SYS', 'USER')

        self.assertEqual(ctx.exception.model, 'gpt-retired-1')
        self.assertEqual(ctx.exception.providerDisplay, 'OpenAI ChatGPT')

    def test_authentication_error_becomes_invalid_api_key_error(self):

        client = openaiClient(exc=self.fake.AuthenticationError('Incorrect API key provided'))

        with self.assertRaises(AIRules.InvalidApiKeyError) as ctx:
            self.provider.generate(client, 'gpt-x', 'SYS', 'USER')

        self.assertEqual(ctx.exception.providerDisplay, 'OpenAI ChatGPT')

    def test_malformed_json_reply_names_provider_and_suggests_retry(self):

        message = SimpleNamespace(refusal=None, content='{"rule_xml": "unterminated')
        client = openaiClient(message=message)

        with self.assertRaises(RuntimeError) as ctx:
            self.provider.generate(client, 'gpt-x', 'SYS', 'USER')

        text = str(ctx.exception)
        self.assertIn('OpenAI ChatGPT', text)
        self.assertIn('gpt-x', text)
        self.assertIn('try the same request again', text)

if __name__ == '__main__':
    unittest.main()
