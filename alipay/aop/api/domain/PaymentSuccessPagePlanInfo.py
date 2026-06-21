#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentSuccessPagePlanInfo(AlipayModel):
    activity_id: Optional[str] = None
    activity_status: Optional[str] = None
    begin_time: Optional[str] = None
    end_time: Optional[str] = None
    oper_app_id: Optional[str] = None
    plan_id: Optional[str] = None
    plan_name: Optional[str] = None
    priority: Optional[str] = None
    reject_reason: Optional[str] = None
    service_list: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
