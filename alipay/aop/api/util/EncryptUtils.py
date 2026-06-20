#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''
Created on 2017-12-20

@author: liuqun
'''
from __future__ import annotations
import base64
import os

from alipay.aop.api.exception.Exception import RequestException
from Crypto.Cipher import AES


BLOCK_SIZE: int = AES.block_size
pad = lambda s, length: s + (BLOCK_SIZE - length % BLOCK_SIZE) * chr(BLOCK_SIZE - length % BLOCK_SIZE)
unpad = lambda s: s[:-ord(s[len(s) - 1:])]


def encrypt_content(content: str, encrypt_type: str, encrypt_key: str, charset: str) -> str:
    if "AES" == encrypt_type.upper():
        return aes_encrypt_content(content, encrypt_key, charset)
    raise RequestException("当前不支持该算法类型encrypt_type=" + encrypt_type)


def aes_encrypt_content(content: str, encrypt_key: str, charset: str) -> str:
    length = len(bytes(content, encoding=charset))
    padded_content = pad(content, length)
    iv = os.urandom(BLOCK_SIZE)
    cryptor = AES.new(base64.b64decode(encrypt_key), AES.MODE_CBC, iv)
    encrypted_content = cryptor.encrypt(padded_content.encode(charset))
    # 标准格式: base64(iv + ciphertext)，IV 随密文一起传输
    encrypted_content = base64.b64encode(iv + encrypted_content)
    encrypted_content = str(encrypted_content, encoding=charset)
    return encrypted_content


def decrypt_content(encrypted_content: str, encrypt_type: str, encrypt_key: str, charset: str) -> str:
    if "AES" == encrypt_type.upper():
        return aes_decrypt_content(encrypted_content, encrypt_key, charset)
    raise RequestException("当前不支持该算法类型encrypt_type=" + encrypt_type)


def aes_decrypt_content(encrypted_content: str, encrypt_key: str, charset: str) -> str:
    raw = base64.b64decode(encrypted_content)
    if len(raw) <= BLOCK_SIZE:
        raise RequestException("密文长度不足，无法解密")
    # 从前 16 字节提取 IV，剩余部分为密文
    iv = raw[:BLOCK_SIZE]
    ciphertext = raw[BLOCK_SIZE:]
    cryptor = AES.new(base64.b64decode(encrypt_key), AES.MODE_CBC, iv)
    content = unpad(cryptor.decrypt(ciphertext))
    content = content.decode(charset)
    return content
