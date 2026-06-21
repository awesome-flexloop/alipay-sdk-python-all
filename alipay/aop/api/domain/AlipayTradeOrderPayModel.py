#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BuyerPayDetail import BuyerPayDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeOrderPayModel(AlipayModel):
    advance_payment_type: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    buyer_pay_detail: Optional[List[BuyerPayDetail]] = None
    fulfillment_amount: Optional[str] = None
    is_async_pay: Optional[str] = None
    order_pay_mode: Optional[str] = None
    out_request_no: Optional[str] = None
    product_code: Optional[str] = None
    total_amount: Optional[str] = None
    trade_no: Optional[str] = None
