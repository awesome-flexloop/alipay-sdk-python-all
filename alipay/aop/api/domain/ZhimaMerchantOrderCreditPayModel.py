#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantOrderCreditPayModel(AlipayModel):
    coupon_amount: Optional[str] = None
    order_operate_type: Optional[str] = None
    out_order_no: Optional[str] = None
    out_trans_no: Optional[str] = None
    pay_amount: Optional[str] = None
    remark: Optional[str] = None
    use_coupon: Optional[str] = None
    zm_order_no: Optional[str] = None
