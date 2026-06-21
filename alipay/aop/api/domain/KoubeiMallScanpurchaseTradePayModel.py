#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MallDiscountDetail import MallDiscountDetail
from alipay.aop.api.domain.MallGoodsDetail import MallGoodsDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMallScanpurchaseTradePayModel(AlipayModel):
    advance_order_id: Optional[str] = None
    buyer_user_id: Optional[str] = None
    discount_details: Optional[List[MallDiscountDetail]] = None
    discountable_amount: Optional[str] = None
    goods_detail: Optional[List[MallGoodsDetail]] = None
    out_trade_no: Optional[str] = None
    total_amount: Optional[str] = None
    undiscountable_amount: Optional[str] = None
