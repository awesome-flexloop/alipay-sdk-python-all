#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCityserviceExtOrderSyncModel(AlipayModel):
    app_code: Optional[str] = None
    appid: Optional[str] = None
    body: Optional[str] = None
    buyer_id: Optional[str] = None
    category_code: Optional[str] = None
    ext: Optional[str] = None
    gmt_service: Optional[str] = None
    open_id: Optional[str] = None
    order_type: Optional[str] = None
    out_request_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    product_code: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_reason: Optional[str] = None
    subject: Optional[str] = None
    total_amount: Optional[str] = None
    trade_no: Optional[str] = None
