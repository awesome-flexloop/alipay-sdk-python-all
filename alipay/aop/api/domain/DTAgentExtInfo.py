#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DTAgentExtInfo(AlipayModel):
    param_key: Optional[str] = None
    param_value: Optional[str] = None
