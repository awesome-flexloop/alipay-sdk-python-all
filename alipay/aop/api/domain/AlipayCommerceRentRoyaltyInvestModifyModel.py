#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentRoyaltyInvestModifyModel(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    expect_royalty_time: Optional[str] = None
    order_id: Optional[str] = None
    royalty_interest_price: Optional[str] = None
    royalty_period: Optional[str] = None
    royalty_price: Optional[str] = None
    royalty_principal_price: Optional[str] = None
    royalty_stage: Optional[str] = None
    royalty_type: Optional[str] = None
