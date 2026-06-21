#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DamagesConsultInfo(AlipayModel):
    can_close: Optional[str] = None
    damages_cash: Optional[str] = None
    damages_rate: Optional[str] = None
    damages_type: Optional[str] = None
    need_damages: Optional[str] = None
    refund_cash: Optional[str] = None
    refuse_close_reason: Optional[str] = None
