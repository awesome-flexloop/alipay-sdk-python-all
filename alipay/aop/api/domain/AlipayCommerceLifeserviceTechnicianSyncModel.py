#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LifeServiceAttr import LifeServiceAttr
from alipay.aop.api.domain.ScheduleWeekPlanInfo import ScheduleWeekPlanInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLifeserviceTechnicianSyncModel(AlipayModel):
    avatar_file_id: Optional[str] = None
    career_start_month: Optional[str] = None
    nick: Optional[str] = None
    out_technician_id: Optional[str] = None
    phone: Optional[str] = None
    service_ids: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
    technician_attrs: Optional[List[LifeServiceAttr]] = None
    technician_id: Optional[str] = None
    title: Optional[str] = None
    week_plans: Optional[List[ScheduleWeekPlanInfo]] = None
