#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiBenefitOrderCloseModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    biz_time: Optional[str] = None
    order_id: Optional[str] = None
    scene: Optional[str] = None
