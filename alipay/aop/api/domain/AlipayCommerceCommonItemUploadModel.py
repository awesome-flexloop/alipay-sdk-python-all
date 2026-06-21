#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtInfoPair import ExtInfoPair
from alipay.aop.api.domain.IndustryItemSkuSyncRequest import IndustryItemSkuSyncRequest
from alipay.aop.api.domain.ItemDeliveryInfoSyncRequest import ItemDeliveryInfoSyncRequest
from alipay.aop.api.domain.ItemPromoInfoSyncRequest import ItemPromoInfoSyncRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCommonItemUploadModel(AlipayModel):
    biz_item_info: Optional[List[ExtInfoPair]] = None
    biz_item_type: Optional[str] = None
    biz_scene: Optional[str] = None
    category_id: Optional[str] = None
    delivery_infos: Optional[ItemDeliveryInfoSyncRequest] = None
    ext_info: Optional[List[ExtInfoPair]] = None
    item_desc: Optional[str] = None
    item_highlight_list: Optional[str] = None
    item_id: Optional[str] = None
    item_image_list: Optional[str] = None
    item_main_image: Optional[str] = None
    item_name: Optional[str] = None
    item_spec_list: Optional[List[ExtInfoPair]] = None
    item_title: Optional[str] = None
    item_url: Optional[str] = None
    original_price: Optional[str] = None
    price: Optional[str] = None
    price_unit: Optional[str] = None
    promo_infos: Optional[ItemPromoInfoSyncRequest] = None
    sell_status: Optional[str] = None
    sku_list: Optional[List[IndustryItemSkuSyncRequest]] = None
    stock_num: Optional[str] = None
