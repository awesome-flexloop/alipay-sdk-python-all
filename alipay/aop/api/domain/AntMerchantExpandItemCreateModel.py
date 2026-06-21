#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemLabelCreateInfo import ItemLabelCreateInfo
from alipay.aop.api.domain.ItemSkuCreateInfo import ItemSkuCreateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandItemCreateModel(AlipayModel):
    detail_url: Optional[str] = None
    ext_info: Optional[str] = None
    external_item_id: Optional[str] = None
    front_category_id: Optional[str] = None
    label_list: Optional[List[ItemLabelCreateInfo]] = None
    main_pic: Optional[str] = None
    name: Optional[str] = None
    scene: Optional[str] = None
    sku_list: Optional[List[ItemSkuCreateInfo]] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
