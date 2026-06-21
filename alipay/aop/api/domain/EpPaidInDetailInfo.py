#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpPaidInDetailInfo(AlipayModel):
    paid_in_contributive_currency: Optional[str] = None
    paid_in_contributive_date: Optional[str] = None
    paid_in_contributive_money: Optional[str] = None
    paid_in_contributive_way: Optional[str] = None
