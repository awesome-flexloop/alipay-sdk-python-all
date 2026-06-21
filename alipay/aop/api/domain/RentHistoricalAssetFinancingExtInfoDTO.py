#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentHistoricalAssetFinancingExtInfoDTO(AlipayModel):
    paid_period: Optional[str] = None
    paid_price: Optional[str] = None
    start_financing_period: Optional[str] = None
    unpaid_period: Optional[str] = None
    unpaid_price: Optional[str] = None
