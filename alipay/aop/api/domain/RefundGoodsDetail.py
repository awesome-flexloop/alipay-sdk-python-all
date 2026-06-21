#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundGoodsDetail(AlipayModel):
    goods_id: Optional[str] = None
    out_certificate_no_list: Optional[str] = None
    out_item_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    refund_amount: Optional[str] = None
