#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LifeServiceAttr import LifeServiceAttr
from alipay.aop.api.domain.ScheduleWeekPlanInfo import ScheduleWeekPlanInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLifeserviceServiceSyncModel(AlipayModel):
    book_with_technician: Optional[str] = None
    fulfillment_type: Optional[str] = None
    out_service_id: Optional[str] = None
    service_attrs: Optional[List[LifeServiceAttr]] = None
    service_id: Optional[str] = None
    service_name: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
    week_plans: Optional[List[ScheduleWeekPlanInfo]] = None
