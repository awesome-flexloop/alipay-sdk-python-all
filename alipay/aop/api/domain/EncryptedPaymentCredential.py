#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EncryptedPaymentCredential(AlipayModel):
    data: Optional[str] = None
    ephemeral_public_key: Optional[str] = None
    public_key_hash: Optional[str] = None
    version: Optional[str] = None
