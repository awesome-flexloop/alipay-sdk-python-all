#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LifeServiceAttr import LifeServiceAttr
from alipay.aop.api.domain.ScheduleWeekPlanInfo import ScheduleWeekPlanInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLifeserviceShopSyncModel(AlipayModel):
    book_interval: Optional[str] = None
    book_need_confirm: Optional[str] = None
    max_book_count: Optional[str] = None
    msg_app_id: Optional[str] = None
    out_shop_id: Optional[str] = None
    shop_attrs: Optional[List[LifeServiceAttr]] = None
    shop_id: Optional[str] = None
    shop_type: Optional[str] = None
    status: Optional[str] = None
    stock_fetch_type: Optional[str] = None
    stock_query_app_id: Optional[str] = None
    week_plans: Optional[List[ScheduleWeekPlanInfo]] = None
