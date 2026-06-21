#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiValidStrategy(AlipayModel):
    gmt_invalid: Optional[str] = None
    gmt_sign: Optional[str] = None
    gmt_valid: Optional[str] = None
    invalid_type: Optional[str] = None
    valid_type: Optional[str] = None
