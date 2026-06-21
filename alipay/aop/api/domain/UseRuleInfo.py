#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UseRuleInfo(AlipayModel):
    suitable_shops: Optional[str] = None
    use_mode: Optional[str] = None
