#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemExt import ItemExt
from alipay.aop.api.domain.ItemProperty import ItemProperty
from alipay.aop.api.domain.ItemUrl import ItemUrl
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppAppcontentItemModifyModel(AlipayModel):
    barcode: Optional[str] = None
    barcode_type: Optional[str] = None
    biz_extends: Optional[List[ItemExt]] = None
    biz_unique_id: Optional[str] = None
    category_id: Optional[str] = None
    custom_properties: Optional[ItemProperty] = None
    description: Optional[str] = None
    detail_pic_paths: Optional[str] = None
    detail_urls: Optional[List[ItemUrl]] = None
    item_id: Optional[str] = None
    major_pic_path: Optional[str] = None
    origin_price: Optional[str] = None
    sale_price: Optional[str] = None
    status: Optional[str] = None
    stock_status: Optional[str] = None
    title: Optional[str] = None
