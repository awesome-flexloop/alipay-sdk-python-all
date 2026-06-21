#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ObfBillAcceptanceRequest(AlipayModel):
    amortization_rule: Optional[str] = None
    bill_amount_cent: Optional[str] = None
    bill_amount_currency_code: Optional[str] = None
    bill_end_date: Optional[str] = None
    bill_period: Optional[str] = None
    bill_start_date: Optional[str] = None
    channel_commodity_code: Optional[str] = None
    channel_commodity_name: Optional[str] = None
    cloud_provider: Optional[str] = None
    customer_name: Optional[str] = None
    idempotent_key: Optional[str] = None
    ou_code: Optional[str] = None
    our_contract_entity: Optional[str] = None
    out_order_id: Optional[str] = None
    properties: Optional[str] = None
    settle_rate: Optional[str] = None
    source_type: Optional[str] = None
    source_uid: Optional[str] = None
    strategy_identity: Optional[str] = None
    tax_rate: Optional[str] = None
