#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantOrderRentCreateModel(AlipayModel):
    address: Optional[str] = None
    borrow_cycle: Optional[str] = None
    borrow_cycle_unit: Optional[str] = None
    borrow_shop_name: Optional[str] = None
    borrow_time: Optional[str] = None
    cert_no: Optional[str] = None
    credit_biz: Optional[str] = None
    deposit_amount: Optional[str] = None
    deposit_state: Optional[str] = None
    expiry_time: Optional[str] = None
    extend_info: Optional[str] = None
    goods_name: Optional[str] = None
    invoke_return_url: Optional[str] = None
    invoke_state: Optional[str] = None
    invoke_type: Optional[str] = None
    mobile_no: Optional[str] = None
    name: Optional[str] = None
    notify_url: Optional[str] = None
    out_order_no: Optional[str] = None
    product_code: Optional[str] = None
    rent_amount: Optional[str] = None
    rent_info: Optional[str] = None
    rent_settle_type: Optional[str] = None
    rent_unit: Optional[str] = None
