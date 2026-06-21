#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PricingVO(AlipayModel):
    bid: Optional[str] = None
    currency: Optional[str] = None
    currency_unit: Optional[str] = None
    expiry_timestamp: Optional[str] = None
    generate_timestamp: Optional[str] = None
    maturity_date: Optional[str] = None
    maximum_bid_amount: Optional[str] = None
    maximum_offer_amount: Optional[str] = None
    memo: Optional[str] = None
    mid: Optional[str] = None
    minimum_bid_amount: Optional[str] = None
    minimum_offer_amount: Optional[str] = None
    offer: Optional[str] = None
    period: Optional[str] = None
    rate_reference_id: Optional[str] = None
    rate_type: Optional[str] = None
    spot_bid: Optional[str] = None
    spot_mid: Optional[str] = None
    spot_offer: Optional[str] = None
    start_timestamp: Optional[str] = None
    symbol: Optional[str] = None
    threshold_timestamp: Optional[str] = None
    valid_timestamp: Optional[str] = None
