#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishCategorySimplifyInfo import KbdishCategorySimplifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishMenuSyncModel(AlipayModel):
    bg_image: Optional[str] = None
    biz_type: Optional[str] = None
    category_list: Optional[List[KbdishCategorySimplifyInfo]] = None
    cook_name: Optional[str] = None
    end_date: Optional[str] = None
    end_time: Optional[str] = None
    operator: Optional[str] = None
    out_shop_id: Optional[str] = None
    period_type: Optional[str] = None
    period_value: Optional[str] = None
    start_date: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
