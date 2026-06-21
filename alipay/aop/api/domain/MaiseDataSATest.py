#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MaiseDataSATest(AlipayModel):
    key_a: Optional[str] = None
    key_b: Optional[str] = None
    key_c: Optional[str] = None
