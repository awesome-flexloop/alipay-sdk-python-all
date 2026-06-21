#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Bill(AlipayModel):
    bill_date: Optional[str] = None
    bill_status: Optional[str] = None
    bill_type: Optional[str] = None
    biz_app_id: Optional[str] = None
    currency: Optional[str] = None
    discount_amount: Optional[str] = None
    env_id: Optional[str] = None
    env_name: Optional[str] = None
    fee_item_name: Optional[str] = None
    fee_item_unit: Optional[str] = None
    original_unit_amount: Optional[str] = None
    owed_amount: Optional[str] = None
    paid_amount: Optional[str] = None
    product_name: Optional[str] = None
    trade_amount: Optional[str] = None
    trade_total_amount: Optional[str] = None
    usage: Optional[str] = None
