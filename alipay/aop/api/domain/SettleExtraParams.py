#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SettleExtraParams(AlipayModel):
    quit_type: Optional[str] = None
    scene_pay_link_info: Optional[str] = None
    settle_adjust_reason: Optional[str] = None
