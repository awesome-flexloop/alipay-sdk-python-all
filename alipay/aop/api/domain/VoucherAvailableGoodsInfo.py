#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherAvailableGoodsInfo(AlipayModel):
    available_goods_sku_ids: Optional[str] = None
    exclude_goods_sku_ids: Optional[str] = None
    goods_description: Optional[str] = None
    goods_detail: Optional[str] = None
    goods_detail_images: Optional[str] = None
    goods_detail_rich_description: Optional[str] = None
    goods_name: Optional[str] = None
    origin_amount: Optional[str] = None
