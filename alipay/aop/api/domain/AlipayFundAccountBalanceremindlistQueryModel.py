#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundAccountBalanceremindlistQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    monitor_user_id: Optional[str] = None
    monitor_user_open_id: Optional[str] = None
    product_code: Optional[str] = None
    third_biz_scene: Optional[str] = None
