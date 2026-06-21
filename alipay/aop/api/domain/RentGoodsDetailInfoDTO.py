#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentGoodsDetailInfoDTO(AlipayModel):
    body: Optional[str] = None
    goods_picture_ids: Optional[str] = None
    image_material_id: Optional[str] = None
    imei: Optional[str] = None
    item_brand: Optional[str] = None
    item_category: Optional[str] = None
    item_cnt: Optional[str] = None
    item_description: Optional[str] = None
    item_fineness: Optional[str] = None
    item_fineness_grade: Optional[str] = None
    item_name: Optional[str] = None
    item_type: Optional[str] = None
    item_value: Optional[str] = None
    out_item_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    rent_model: Optional[str] = None
    sale_price: Optional[str] = None
    supervised: Optional[str] = None
