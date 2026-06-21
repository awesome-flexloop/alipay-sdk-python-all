#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AplusVerifyDetailList(AlipayModel):
    biz_time: Optional[str] = None
    certificate_code: Optional[str] = None
    certificate_id: Optional[str] = None
    certificate_original_price: Optional[str] = None
    certificate_real_price: Optional[str] = None
    data_type: Optional[str] = None
    gmt_create: Optional[str] = None
    item_id: Optional[str] = None
    item_title: Optional[str] = None
    merchant_fund_amount: Optional[str] = None
    merchant_real_receipt_amount: Optional[str] = None
    order_amount: Optional[str] = None
    order_no: Optional[str] = None
    other_fund_amount: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_order_id: Optional[str] = None
    partner_id: Optional[str] = None
    partner_open_id: Optional[str] = None
    platform_fund_amount: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
    user_open_id: Optional[str] = None
    verify_order_no: Optional[str] = None
    verify_shop_id: Optional[str] = None
