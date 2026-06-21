#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PlanInfo import PlanInfo
from alipay.aop.api.domain.TaskEffectScope import TaskEffectScope
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class YunTaskTemplateInfoDTO(AlipayModel):
    applet_id: Optional[str] = None
    creator_uid: Optional[str] = None
    effect_scope: Optional[TaskEffectScope] = None
    funder_id: Optional[str] = None
    funder_type: Optional[str] = None
    gmt_create: Optional[str] = None
    incentive: Optional[str] = None
    incentive_extended_period: Optional[str] = None
    incentive_mode: Optional[str] = None
    incentive_rule: Optional[str] = None
    organizer_id: Optional[str] = None
    organizer_name: Optional[str] = None
    organizer_type: Optional[str] = None
    owner_pid: Optional[str] = None
    plan_info: Optional[PlanInfo] = None
    status: Optional[str] = None
    support_unified_material_code: Optional[str] = None
    task_desc: Optional[str] = None
    task_end_time: Optional[str] = None
    task_img: Optional[str] = None
    task_name: Optional[str] = None
    task_rule_pic: Optional[str] = None
    task_start_time: Optional[str] = None
    task_template_id: Optional[str] = None
    task_type: Optional[str] = None
