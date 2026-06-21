#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingDataMallShopitemsQueryModel(AlipayModel):
    collect_type: Optional[str] = None
    mall_id: Optional[str] = None
    max_coupons_num: Optional[str] = None
    max_items_num: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    product_id: Optional[str] = None
    product_version: Optional[str] = None
    user_id: Optional[str] = None
