#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScheduleWeekPlanInfo import ScheduleWeekPlanInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardBookingserviceSyncModel(AlipayModel):
    book_with_item: Optional[str] = None
    book_with_technician: Optional[str] = None
    items: Optional[str] = None
    out_service_id: Optional[str] = None
    service_id: Optional[str] = None
    service_name: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
    week_plans: Optional[List[ScheduleWeekPlanInfo]] = None
