#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BarcodeInfoVO import BarcodeInfoVO
from alipay.aop.api.domain.ItemCategoryVO import ItemCategoryVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemVO(AlipayModel):
    barcode_info: Optional[BarcodeInfoVO] = None
    can_be_search: Optional[str] = None
    desc: Optional[str] = None
    feature: Optional[str] = None
    has_price: Optional[str] = None
    image_list: Optional[str] = None
    item_id: Optional[str] = None
    main_image: Optional[str] = None
    original_price: Optional[str] = None
    platform_category: Optional[ItemCategoryVO] = None
    platform_item_id: Optional[str] = None
    price: Optional[str] = None
    price_unit: Optional[str] = None
    src_path: Optional[str] = None
    stock_status: Optional[str] = None
    title: Optional[str] = None
