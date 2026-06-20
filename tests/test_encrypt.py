# -*- coding: utf-8 -*-
"""测试 AES 加解密模块。"""
import base64
import os

from alipay.aop.api.util.EncryptUtils import encrypt_content, decrypt_content


CHARSET = "utf-8"


class TestAES:
    """测试 AES-CBC 加解密往返。"""

    def test_roundtrip(self, aes_key):
        original = '{"out_trade_no":"20240620001","total_amount":"0.01"}'
        encrypted = encrypt_content(original, "AES", aes_key, CHARSET)
        assert encrypted != original
        decrypted = decrypt_content(encrypted, "AES", aes_key, CHARSET)
        assert decrypted == original

    def test_roundtrip_chinese(self, aes_key):
        original = '{"body":"测试商品","subject":"支付标题"}'
        encrypted = encrypt_content(original, "AES", aes_key, CHARSET)
        decrypted = decrypt_content(encrypted, "AES", aes_key, CHARSET)
        assert decrypted == original

    def test_roundtrip_empty_string(self, aes_key):
        original = ''
        encrypted = encrypt_content(original, "AES", aes_key, CHARSET)
        decrypted = decrypt_content(encrypted, "AES", aes_key, CHARSET)
        assert decrypted == original

    def test_different_keys_produce_different_results(self, aes_key):
        import base64
        other_key = base64.b64encode(os.urandom(16)).decode('utf-8')
        content = "test"
        enc1 = encrypt_content(content, "AES", aes_key, CHARSET)
        enc2 = encrypt_content(content, "AES", other_key, CHARSET)
        assert enc1 != enc2

    def test_iv_is_random(self, aes_key):
        """每次加密应产生不同的密文（因为 IV 随机）。"""
        content = "same_content"
        enc1 = encrypt_content(content, "AES", aes_key, CHARSET)
        enc2 = encrypt_content(content, "AES", aes_key, CHARSET)
        assert enc1 != enc2

    def test_long_text(self, aes_key):
        original = "x" * 5000
        encrypted = encrypt_content(original, "AES", aes_key, CHARSET)
        decrypted = decrypt_content(encrypted, "AES", aes_key, CHARSET)
        assert decrypted == original

    def test_wrong_key_decrypt_fails(self, aes_key):
        import base64
        wrong_key = base64.b64encode(os.urandom(16)).decode('utf-8')
        encrypted = encrypt_content("data", "AES", aes_key, CHARSET)
        try:
            result = decrypt_content(encrypted, "AES", wrong_key, CHARSET)
            # 如果解密没抛异常，内容应不是原始数据（padding 错误导致乱码）
            assert result != "data"
        except Exception:
            pass  # 解密失败也是合理结果

    def test_invalid_encrypt_type(self):
        from alipay.aop.api.exception.Exception import RequestException
        try:
            encrypt_content("data", "DES", "key", CHARSET)
            assert False, "应抛出异常"
        except RequestException:
            pass
