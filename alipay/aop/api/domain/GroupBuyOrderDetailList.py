#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupBuyOrderDetailList(AlipayModel):
    certificate_count: Optional[str] = None
    certificate_id_list: Optional[str] = None
    certificate_status_mapping: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    item_id: Optional[str] = None
    item_title: Optional[str] = None
    merchant_discount: Optional[str] = None
    merchant_real_receipt_amount: Optional[str] = None
    order_id: Optional[str] = None
    order_status: Optional[str] = None
    partner_id: Optional[str] = None
    partner_open_id: Optional[str] = None
    platform_discount: Optional[str] = None
    real_pay_amount: Optional[str] = None
    third_discount: Optional[str] = None
    total_amount: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
    user_open_id: Optional[str] = None
