#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GoodsDetail import GoodsDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankEcnyTradePayModel(AlipayModel):
    auth_code: Optional[str] = None
    body: Optional[str] = None
    extend_params: Optional[str] = None
    goods_detail: Optional[List[GoodsDetail]] = None
    merchant_id: Optional[str] = None
    merchant_order_no: Optional[str] = None
    operator_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    passback_params: Optional[str] = None
    product_code: Optional[str] = None
    scene: Optional[str] = None
    store_id: Optional[str] = None
    subject: Optional[str] = None
    terminal_id: Optional[str] = None
    timeout_express: Optional[str] = None
    total_amount: Optional[str] = None
