#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TradeRecord(AlipayModel):
    alipay_order_no: Optional[str] = None
    create_time: Optional[str] = None
    in_out_type: Optional[str] = None
    merchant_order_no: Optional[str] = None
    modified_time: Optional[str] = None
    opposite_logon_id: Optional[str] = None
    opposite_name: Optional[str] = None
    opposite_open_id: Optional[str] = None
    opposite_user_id: Optional[str] = None
    order_from: Optional[str] = None
    order_status: Optional[str] = None
    order_title: Optional[str] = None
    order_type: Optional[str] = None
    owner_logon_id: Optional[str] = None
    owner_name: Optional[str] = None
    owner_open_id: Optional[str] = None
    owner_user_id: Optional[str] = None
    partner_id: Optional[str] = None
    service_charge: Optional[str] = None
    total_amount: Optional[str] = None
