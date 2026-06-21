#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExClientRateVO(AlipayModel):
    agreement_id: Optional[str] = None
    base_ccy: Optional[str] = None
    bid_rate: Optional[str] = None
    client_bid_rate: Optional[str] = None
    client_id: Optional[str] = None
    client_offer_rate: Optional[str] = None
    currency_pair: Optional[str] = None
    expiry_time: Optional[str] = None
    generate_date: Optional[str] = None
    generate_time: Optional[str] = None
    guaranteed: Optional[str] = None
    maturity_date: Optional[str] = None
    maximum_bid_amount: Optional[str] = None
    maximum_offer_amount: Optional[str] = None
    mid_rate: Optional[str] = None
    minimum_bid_amount: Optional[str] = None
    minimum_offer_amount: Optional[str] = None
    offer_rate: Optional[str] = None
    on_off_shore: Optional[str] = None
    origin_rate_inst: Optional[str] = None
    origin_rate_ref: Optional[str] = None
    period: Optional[str] = None
    profile_id: Optional[str] = None
    quote_ccy: Optional[str] = None
    rate_ref: Optional[str] = None
    rate_time: Optional[str] = None
    rate_type: Optional[str] = None
    sp_bid: Optional[str] = None
    sp_mid: Optional[str] = None
    sp_offer: Optional[str] = None
    standard_product_rate_id: Optional[str] = None
    start_time: Optional[str] = None
    sub_agreement_id: Optional[str] = None
    threshold_time: Optional[str] = None
    time_zone: Optional[str] = None
    transaction_ccy_type: Optional[str] = None
    valid_time: Optional[str] = None
