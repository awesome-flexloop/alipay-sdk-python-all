#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EncryptConfigExt(AlipayModel):
    app_number: Optional[str] = None
    encrypt_type: Optional[str] = None
    id: Optional[str] = None
    secret_key: Optional[str] = None
