#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentInfoDTO(AlipayModel):
    addon_period_num: Optional[str] = None
    addon_real_rent_price: Optional[str] = None
    buyout_price: Optional[str] = None
    deposit_price: Optional[str] = None
    finish_real_rent_price: Optional[str] = None
    initial_rent_price: Optional[str] = None
    period_num: Optional[str] = None
    period_real_rent_price: Optional[str] = None
    rent_end_time: Optional[str] = None
    rent_start_time: Optional[str] = None
