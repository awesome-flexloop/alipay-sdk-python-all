#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPeUserOrderSyncModel(AlipayModel):
    buyer_id: Optional[str] = None
    credit_biz_order_id: Optional[str] = None
    open_id: Optional[str] = None
    order_amount: Optional[str] = None
    order_info: Optional[str] = None
    out_order_no: Optional[str] = None
    out_request_no: Optional[str] = None
    product_code: Optional[str] = None
    seller_id: Optional[str] = None
    sub_out_order_no: Optional[str] = None
    trade_no: Optional[str] = None
