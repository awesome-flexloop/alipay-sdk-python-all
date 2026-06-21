#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FuelItemLabelCreateInfo import FuelItemLabelCreateInfo
from alipay.aop.api.domain.FuelItemSkuCreateInfo import FuelItemSkuCreateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceGasItemModifyModel(AlipayModel):
    detail_url: Optional[str] = None
    ext_info: Optional[str] = None
    external_item_id: Optional[str] = None
    front_category_id: Optional[str] = None
    item_id: Optional[str] = None
    label_list: Optional[List[FuelItemLabelCreateInfo]] = None
    main_pic: Optional[str] = None
    name: Optional[str] = None
    op_timestamp: Optional[str] = None
    scene: Optional[str] = None
    sku_list: Optional[List[FuelItemSkuCreateInfo]] = None
    status: Optional[str] = None
