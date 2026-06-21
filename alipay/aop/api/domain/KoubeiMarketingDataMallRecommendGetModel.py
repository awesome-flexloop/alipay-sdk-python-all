#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingDataMallRecommendGetModel(AlipayModel):
    count: Optional[str] = None
    data_type: Optional[str] = None
    device_id: Optional[str] = None
    mall_id: Optional[str] = None
    shop_category_ids: Optional[str] = None
    start: Optional[str] = None
    user_id: Optional[str] = None
