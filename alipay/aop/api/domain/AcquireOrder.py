#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PaymentGoods import PaymentGoods
from alipay.aop.api.domain.ReferenceId import ReferenceId
from alipay.aop.api.domain.Shipping import Shipping
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AcquireOrder(AlipayModel):
    buyer_out_member_id: Optional[ReferenceId] = None
    goods: Optional[List[PaymentGoods]] = None
    order_amount: Optional[str] = None
    order_create_time: Optional[str] = None
    order_currency: Optional[str] = None
    order_expiry_time: Optional[str] = None
    out_order_id: Optional[str] = None
    remark: Optional[str] = None
    seller_out_member_id: Optional[ReferenceId] = None
    shipping: Optional[Shipping] = None
