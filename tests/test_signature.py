# -*- coding: utf-8 -*-
"""测试签名/验签模块。"""
import base64
import json
import rsa

from alipay.aop.api.util.SignatureUtils import (
    sign_with_rsa,
    sign_with_rsa2,
    verify_with_rsa,
    get_sign_content,
    fill_private_key_marker,
    fill_public_key_marker,
)


class TestSignContent:
    """测试签名内容生成。"""

    def test_alphabetic_order(self):
        """签名内容应按 key 字母序排列。"""
        params = {"c": "3", "a": "1", "b": "2"}
        result = get_sign_content(params)
        assert result == "a=1&b=2&c=3"

    def test_non_string_value_json_dump(self):
        """非字符串值应转为 JSON。"""
        params = {"data": {"k": "v"}}
        result = get_sign_content(params)
        assert result == 'data={"k": "v"}'

    def test_empty(self):
        assert get_sign_content({}) == ""


class TestRSA2:
    """测试 RSA2(SHA-256) 签名与验签。"""

    def test_sign_and_verify(self, rsa_keys):
        content = "a=1&b=2&method=alipay.trade.pay"
        charset = "utf-8"
        sign = sign_with_rsa2(rsa_keys['private_key_clean'], content, charset)
        assert sign
        # 用 rsa 库直接验证
        message = content.encode(charset)
        raw_sig = base64.b64decode(sign)
        verified = rsa.verify(message, raw_sig, rsa_keys['pub'])
        assert verified == 'SHA-256'

    def test_tampered_content_fails(self, rsa_keys):
        """篡改内容后验签应失败。"""
        content1 = "a=1&b=2"
        content2 = "a=1&b=3"
        sign = sign_with_rsa2(rsa_keys['private_key_clean'], content1, "utf-8")
        # 用篡改后的内容验签应失败
        raw_sig = base64.b64decode(sign)
        try:
            rsa.verify(content2.encode("utf-8"), raw_sig, rsa_keys['pub'])
            assert False, "篡改后的内容不应通过验签"
        except rsa.VerificationError:
            pass

    def test_wrong_key_fails(self, rsa_keys):
        """错误密钥验签应失败。"""
        content = "a=1&b=2"
        sign = sign_with_rsa2(rsa_keys['private_key_clean'], content, "utf-8")
        # 用另一对密钥验签
        other_pub, _ = rsa.newkeys(512)
        raw_sig = base64.b64decode(sign)
        try:
            rsa.verify(content.encode("utf-8"), raw_sig, other_pub)
            assert False, "错误密钥不应通过验签"
        except rsa.VerificationError:
            pass


class TestRSA1:
    """测试 RSA(SHA-1) 旧签名。"""

    def test_sign_rsa1(self, rsa_keys):
        content = "a=1&method=test"
        sign = sign_with_rsa(rsa_keys['private_key_clean'], content, "utf-8")
        assert sign
        raw_sig = base64.b64decode(sign)
        verified = rsa.verify(content.encode("utf-8"), raw_sig, rsa_keys['pub'])
        assert verified == 'SHA-1'


class TestKeyMarker:
    """测试密钥 PEM 标记补全。"""

    def test_fill_private_key(self):
        key = "ABCDEFG"
        result = fill_private_key_marker(key)
        assert result.startswith("-----BEGIN RSA PRIVATE KEY-----\n")
        assert result.endswith("\n-----END RSA PRIVATE KEY-----")
        assert "ABCDEFG" in result

    def test_fill_public_key(self):
        key = "ABCDEFG"
        result = fill_public_key_marker(key)
        assert result.startswith("-----BEGIN PUBLIC KEY-----\n")
        assert result.endswith("\n-----END PUBLIC KEY-----")
        assert "ABCDEFG" in result

    def test_no_duplicate_markers(self):
        full = "-----BEGIN RSA PRIVATE KEY-----\nKEYDATA\n-----END RSA PRIVATE KEY-----"
        result = fill_private_key_marker(full)
        assert result == full
