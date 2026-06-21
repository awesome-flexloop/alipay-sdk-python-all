#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdviceVO(AlipayModel):
    client_advice_timestamp: Optional[str] = None
    client_id: Optional[str] = None
    client_ref: Optional[str] = None
    contra_amount: Optional[str] = None
    contra_ccy: Optional[str] = None
    end_to_end_id: Optional[str] = None
    msg_type: Optional[str] = None
    partial_trade: Optional[str] = None
    payment_provider: Optional[str] = None
    payment_type: Optional[str] = None
    profile_id: Optional[str] = None
    rate_ref: Optional[str] = None
    rate_request_mode: Optional[str] = None
    rate_type: Optional[str] = None
    reference_field1: Optional[str] = None
    reference_field2: Optional[str] = None
    reference_field3: Optional[str] = None
    related_message_id: Optional[str] = None
    request_message_id: Optional[str] = None
    requested_rate: Optional[str] = None
    settlement_amount: Optional[str] = None
    settlement_ccy: Optional[str] = None
    side: Optional[str] = None
    slip_point: Optional[str] = None
    source_event_code: Optional[str] = None
    source_product_code: Optional[str] = None
    time_zone: Optional[str] = None
    trade_timestamp: Optional[str] = None
    transaction_amount: Optional[str] = None
    transaction_ccy: Optional[str] = None
    transaction_ccy_type: Optional[str] = None
    transaction_type: Optional[str] = None
    value_date: Optional[str] = None
