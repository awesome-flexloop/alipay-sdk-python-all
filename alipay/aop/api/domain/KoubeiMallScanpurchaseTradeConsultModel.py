#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MallGoodsDetail import MallGoodsDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMallScanpurchaseTradeConsultModel(AlipayModel):
    goods_detail: Optional[List[MallGoodsDetail]] = None
    partner_id: Optional[str] = None
    request_id: Optional[str] = None
    shop_id: Optional[str] = None
    total_amount: Optional[str] = None
    undiscountable_amount: Optional[str] = None
    user_id: Optional[str] = None
