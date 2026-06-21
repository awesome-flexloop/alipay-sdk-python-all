#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalCardExchangeApplyModel(AlipayModel):
    apply_sum: Optional[str] = None
    apply_time: Optional[str] = None
    benefit_id: Optional[str] = None
    biz_no: Optional[str] = None
    cooperate_mode: Optional[str] = None
    open_id: Optional[str] = None
    phone: Optional[str] = None
    user_id: Optional[str] = None
