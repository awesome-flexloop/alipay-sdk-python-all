#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PlanRule import PlanRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityPlanInfo(AlipayModel):
    activity_end_time: Optional[str] = None
    activity_start_time: Optional[str] = None
    confirm_end_time: Optional[str] = None
    invite_order_id: Optional[str] = None
    plan_rule_list: Optional[List[PlanRule]] = None
    plat_activity_agreement: Optional[str] = None
    plat_activity_id: Optional[str] = None
    plat_activity_label_type: Optional[str] = None
    plat_activity_name: Optional[str] = None
    plat_activity_rule_desc: Optional[str] = None
    plat_activity_status: Optional[str] = None
    plat_other_desc: Optional[str] = None
