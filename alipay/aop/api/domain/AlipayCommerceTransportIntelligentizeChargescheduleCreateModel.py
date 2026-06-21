#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.WorkSchedulePlan import WorkSchedulePlan
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportIntelligentizeChargescheduleCreateModel(AlipayModel):
    charge_schedule_mode: Optional[str] = None
    city_code: Optional[str] = None
    corp_id: Optional[str] = None
    ext_param: Optional[str] = None
    request_id: Optional[str] = None
    service_task_name: Optional[str] = None
    work_schedule_plan_list: Optional[List[WorkSchedulePlan]] = None
