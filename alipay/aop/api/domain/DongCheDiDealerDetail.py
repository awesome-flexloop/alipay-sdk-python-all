#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DongCheDiDealerDetail(AlipayModel):
    address: Optional[str] = None
    dealer_full_name: Optional[str] = None
    dealer_id: Optional[str] = None
    dealer_name: Optional[str] = None
    dealer_type: Optional[str] = None
    distance: Optional[str] = None
    id: Optional[str] = None
    max_dealer_price: Optional[str] = None
    min_dealer_price: Optional[str] = None
