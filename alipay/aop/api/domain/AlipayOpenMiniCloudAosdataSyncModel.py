#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContentItem import ContentItem
from alipay.aop.api.domain.GenericItem import GenericItem
from alipay.aop.api.domain.GoodItem import GoodItem
from alipay.aop.api.domain.RetailItem import RetailItem
from alipay.aop.api.domain.ShopItemInfo import ShopItemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniCloudAosdataSyncModel(AlipayModel):
    content_list: Optional[List[ContentItem]] = None
    data_type: Optional[str] = None
    generic_item_list: Optional[List[GenericItem]] = None
    goods_list: Optional[List[GoodItem]] = None
    project_id: Optional[str] = None
    retail_item_list: Optional[List[RetailItem]] = None
    shop_list: Optional[List[ShopItemInfo]] = None
