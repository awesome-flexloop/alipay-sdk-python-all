# -*- coding: utf-8 -*-
"""共享测试夹具。"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import pytest
import rsa


@pytest.fixture(scope="session")
def rsa_keys():
    """生成测试用 RSA 密钥对（512-bit）。"""
    pub, priv = rsa.newkeys(512)
    # 导出为 SDK 兼容格式
    pub_pem = pub.save_pkcs1().decode('utf-8')
    # rsa 库生成的公钥头为 RSA PUBLIC KEY，需转为 SDK 期望的 PUBLIC KEY
    pub_clean = pub_pem.replace('-----BEGIN RSA PUBLIC KEY-----\n', '').replace('\n-----END RSA PUBLIC KEY-----', '')
    priv_pem = priv.save_pkcs1().decode('utf-8')
    priv_clean = priv_pem.replace('-----BEGIN RSA PRIVATE KEY-----\n', '').replace('\n-----END RSA PRIVATE KEY-----', '')
    return {
        'pub': pub,
        'priv': priv,
        'public_key_clean': pub_clean,
        'private_key_clean': priv_clean,
    }


@pytest.fixture(scope="session")
def aes_key():
    """生成 128-bit AES 密钥（Base64 编码）。"""
    import base64
    return base64.b64encode(os.urandom(16)).decode('utf-8')
