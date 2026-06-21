#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarViolationInfoPushModel(AlipayModel):
    deal_type: Optional[str] = None
    push_type: Optional[str] = None
    vi_address: Optional[str] = None
    vi_fine: Optional[str] = None
    vi_handled: Optional[str] = None
    vi_number: Optional[str] = None
    vi_point: Optional[str] = None
    vi_time: Optional[str] = None
    vi_type: Optional[str] = None
