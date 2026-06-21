#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MallGoodsDetail import MallGoodsDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMallScanpurchasePreorderCreateModel(AlipayModel):
    biz_scene: Optional[str] = None
    body: Optional[str] = None
    channel: Optional[str] = None
    goods_detail: Optional[List[MallGoodsDetail]] = None
    operator_id: Optional[str] = None
    out_order_no: Optional[str] = None
    shop_id: Optional[str] = None
    store_id: Optional[str] = None
    store_name: Optional[str] = None
    subject: Optional[str] = None
    terminal_id: Optional[str] = None
    total_amount: Optional[str] = None
