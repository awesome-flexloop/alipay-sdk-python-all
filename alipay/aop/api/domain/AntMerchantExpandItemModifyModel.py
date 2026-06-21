#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemLabelModifyInfo import ItemLabelModifyInfo
from alipay.aop.api.domain.ItemSkuModifyInfo import ItemSkuModifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandItemModifyModel(AlipayModel):
    detail_url: Optional[str] = None
    ext_info: Optional[str] = None
    external_item_id: Optional[str] = None
    front_category_id: Optional[str] = None
    item_id: Optional[str] = None
    label_list: Optional[List[ItemLabelModifyInfo]] = None
    main_pic: Optional[str] = None
    name: Optional[str] = None
    op_timestamp: Optional[str] = None
    scene: Optional[str] = None
    sku_list: Optional[List[ItemSkuModifyInfo]] = None
    status: Optional[str] = None
