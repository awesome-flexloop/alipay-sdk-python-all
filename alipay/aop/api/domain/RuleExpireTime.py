#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RuleExpireTime(AlipayModel):
    effect_time: Optional[str] = None
    expire_time: Optional[str] = None
    expire_type: Optional[str] = None
