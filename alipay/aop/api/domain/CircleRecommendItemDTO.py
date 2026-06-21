#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AoiInfoDTO import AoiInfoDTO
from alipay.aop.api.domain.ItemStoreDTO import ItemStoreDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CircleRecommendItemDTO(AlipayModel):
    aoi_info: Optional[AoiInfoDTO] = None
    discount: Optional[str] = None
    item_cover: Optional[str] = None
    item_detail_url: Optional[str] = None
    item_id: Optional[str] = None
    item_label: Optional[str] = None
    item_name: Optional[str] = None
    item_store: Optional[ItemStoreDTO] = None
    original_price: Optional[str] = None
    sales_info: Optional[str] = None
    saved_money: Optional[str] = None
    saved_money_info: Optional[str] = None
    sell_price: Optional[str] = None
    sold_quantity: Optional[str] = None
    store_id: Optional[str] = None
