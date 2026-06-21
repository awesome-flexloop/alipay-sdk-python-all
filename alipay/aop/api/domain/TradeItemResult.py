#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TradeItemResult(AlipayModel):
    alipay_order_no: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_pay: Optional[str] = None
    gmt_refund: Optional[str] = None
    goods_memo: Optional[str] = None
    goods_title: Optional[str] = None
    merchant_order_no: Optional[str] = None
    net_mdiscount: Optional[str] = None
    other_account: Optional[str] = None
    refund_amount: Optional[str] = None
    service_fee: Optional[str] = None
    store_name: Optional[str] = None
    store_no: Optional[str] = None
    total_amount: Optional[str] = None
    trade_status: Optional[str] = None
    trade_type: Optional[str] = None
