#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoyaltyDTO(AlipayModel):
    buy_out_price: Optional[str] = None
    expect_royalty_time: Optional[str] = None
    royalty_interest_price: Optional[str] = None
    royalty_period: Optional[str] = None
    royalty_price: Optional[str] = None
    royalty_principal_price: Optional[str] = None
    royalty_type: Optional[str] = None
