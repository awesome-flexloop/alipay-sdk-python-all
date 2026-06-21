#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DTAgentTagInfo(AlipayModel):
    code: Optional[str] = None
    value: Optional[str] = None
