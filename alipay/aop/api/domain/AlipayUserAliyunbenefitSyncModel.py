#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SkuInfo import SkuInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAliyunbenefitSyncModel(AlipayModel):
    category_code: Optional[str] = None
    item_id: Optional[str] = None
    item_title: Optional[str] = None
    main_pic: Optional[str] = None
    op_action: Optional[str] = None
    op_timestamp: Optional[str] = None
    operator: Optional[str] = None
    reserve_price: Optional[str] = None
    shop_name: Optional[str] = None
    sku_infos: Optional[List[SkuInfo]] = None
