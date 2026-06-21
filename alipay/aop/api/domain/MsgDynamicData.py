#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MsgDynamicData(AlipayModel):
    dynamic_type: Optional[str] = None
    dynamic_value: Optional[str] = None
