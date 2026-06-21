#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetReverseGoodsItem(AlipayModel):
    memo: Optional[str] = None
    phase: Optional[str] = None
    reverse_apply_order_id: Optional[str] = None
    reverse_apply_order_item_id: Optional[str] = None
    type: Optional[str] = None
    value: Optional[str] = None
