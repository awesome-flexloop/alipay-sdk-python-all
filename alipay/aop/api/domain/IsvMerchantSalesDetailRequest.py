#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IsvMerchantSalesDetailRequest(AlipayModel):
    coupons_quantity: Optional[str] = None
    device_detail: Optional[str] = None
    merchant_pid: Optional[str] = None
    mini_appid: Optional[str] = None
    operation_place: Optional[str] = None
    out_biz_no: Optional[str] = None
    promotor_pid: Optional[str] = None
    sales_amount: Optional[str] = None
    sales_quantity: Optional[str] = None
    sub_promotor_pid: Optional[str] = None
    write_off_amount: Optional[str] = None
    write_off_quantity: Optional[str] = None
