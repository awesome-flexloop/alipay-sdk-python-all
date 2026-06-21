#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ActivityBean import ActivityBean
from alipay.aop.api.domain.CodeExtBean import CodeExtBean
from alipay.aop.api.domain.RequireBean import RequireBean
from alipay.aop.api.domain.SkuBean import SkuBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineSmddCateringOrderCreateModel(AlipayModel):
    activity_list: Optional[List[ActivityBean]] = None
    buyer_id: Optional[str] = None
    code_ext: Optional[CodeExtBean] = None
    dining_number: Optional[str] = None
    memo: Optional[str] = None
    out_biz_type: Optional[str] = None
    out_order_id: Optional[str] = None
    request_stamp: Optional[str] = None
    require_info_list: Optional[List[RequireBean]] = None
    shop_id: Optional[str] = None
    sku_list: Optional[List[SkuBean]] = None
    view_delivery_cost: Optional[str] = None
    view_total_price: Optional[str] = None
