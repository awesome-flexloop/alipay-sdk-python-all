#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CodeResult(AlipayModel):
    code: Optional[str] = None
    code_token: Optional[str] = None
    code_url: Optional[str] = None
