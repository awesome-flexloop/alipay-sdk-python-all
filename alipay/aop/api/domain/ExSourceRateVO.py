#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExSourceRateVO(AlipayModel):
    bid: Optional[str] = None
    currency_pair: Optional[str] = None
    currency_unit: Optional[str] = None
    expiry_time: Optional[str] = None
    extended_params: Optional[str] = None
    generate_date: Optional[str] = None
    generate_time: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    guaranteed: Optional[str] = None
    id: Optional[str] = None
    inst: Optional[str] = None
    inst_rate_reference_id: Optional[str] = None
    is_exception: Optional[str] = None
    is_flat: Optional[str] = None
    is_formatted: Optional[str] = None
    is_valid: Optional[str] = None
    maturity_date: Optional[str] = None
    maximum_bid_amount: Optional[str] = None
    maximum_offer_amount: Optional[str] = None
    memo: Optional[str] = None
    mid: Optional[str] = None
    minimum_bid_amount: Optional[str] = None
    minimum_offer_amount: Optional[str] = None
    offer: Optional[str] = None
    on_off_shore: Optional[str] = None
    period: Optional[str] = None
    profile: Optional[str] = None
    quote_type: Optional[str] = None
    rate_method: Optional[str] = None
    rate_source_code: Optional[str] = None
    rate_type: Optional[str] = None
    segment_id: Optional[str] = None
    sp_bid: Optional[str] = None
    sp_mid: Optional[str] = None
    sp_offer: Optional[str] = None
    start_time: Optional[str] = None
    sub_inst: Optional[str] = None
    threshold_time: Optional[str] = None
    valid_time: Optional[str] = None
    zone_expiry_time: Optional[str] = None
    zone_generate_time: Optional[str] = None
    zone_gmt_create: Optional[str] = None
    zone_gmt_modified: Optional[str] = None
    zone_start_time: Optional[str] = None
    zone_threshold_time: Optional[str] = None
    zone_valid_time: Optional[str] = None
