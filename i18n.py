import os
import locale

class I18n:
    def __init__(self, lang=None):
        self.lang = lang or self.detect_system_language()
        self.translations = {}
        self.load_language(self.lang)

    def detect_system_language(self):
        try:
            system_lang, _ = locale.getdefaultlocale()
            if system_lang:
                if 'zh' in system_lang.lower():
                    return 'zh-CN'
                elif 'en' in system_lang.lower():
                    return 'en-US'
        except:
            pass

        return 'en-us'

    def load_language(self, lang):
        self.lang = lang
        lang_file = f"{lang}.txt"
        if os.path.exists(lang_file):
            try:
                with open(lang_file, 'r', encoding='utf-8') as f:
                    for line in f:
                        line = line.strip()
                        if line and '=' in line and not line.startswith('#'):
                            key, value = line.split('=', 1)
                            self.translations[key.strip()] = value.strip()
                print(f"[I18n] Loaded language: {lang}")
            except Exception as e:
                print(f"[I18n] Error loading language file {lang_file}: {e}")

                if lang != 'en-us':
                    self.load_language('en-us')
        else:
            print(f"[I18n] Language file {lang_file} not found")

            if lang != 'en-us':
                self.load_language('en-us')

    def set_language(self, lang):
        """设置语言"""
        old_lang = self.lang
        self.translations = {}
        self.load_language(lang)
        return old_lang != self.lang

    def get(self, key, default=None):
        """获取翻译文本"""
        return self.translations.get(key, default or key)

    def t(self, key, default=None):
        """获取翻译文本的快捷方法"""
        return self.get(key, default)

    def format(self, key, **kwargs):
        """获取翻译文本并格式化"""
        text = self.get(key, key)
        try:
            return text.format(**kwargs)
        except:
            return text

# 翻译实例
i18n = I18n()

def set_language(lang):
    """设置全局语言"""
    return i18n.set_language(lang)

def get_text(key, default=None):
    """获取翻译文本"""
    return i18n.get(key, default)

def t(key, default=None):
    """获取翻译文本的快捷方法"""
    return i18n.t(key, default)

def format_text(key, **kwargs):
    """获取翻译文本并格式化"""
    return i18n.format(key, **kwargs)
