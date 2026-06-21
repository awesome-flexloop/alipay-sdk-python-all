#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtendParams import ExtendParams
from alipay.aop.api.domain.GoodsDetail import GoodsDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAppChannelPreconsultModel(AlipayModel):
    body: Optional[str] = None
    buyer_id: Optional[str] = None
    extend_params: Optional[ExtendParams] = None
    goods_detail: Optional[List[GoodsDetail]] = None
    goods_type: Optional[str] = None
    out_trade_no: Optional[str] = None
    product_code: Optional[str] = None
    subject: Optional[str] = None
    total_amount: Optional[str] = None
