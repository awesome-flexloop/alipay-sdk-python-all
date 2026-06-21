#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetReverseDetail(AlipayModel):
    amount: Optional[str] = None
    assign_item_id: Optional[str] = None
    batch_no: Optional[str] = None
    goods_status: Optional[str] = None
    success: Optional[str] = None
    voucher_time: Optional[str] = None
