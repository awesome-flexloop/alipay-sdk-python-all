#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ManjiangTestComplexOneData(AlipayModel):
    sss: Optional[str] = None
    ssssd: Optional[str] = None
    test_level_one: Optional[str] = None
