#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecruitPlanLight(AlipayModel):
    description: Optional[str] = None
    enroll_end_time: Optional[str] = None
    enroll_scene_type: Optional[str] = None
    enroll_start_time: Optional[str] = None
    logo: Optional[str] = None
    plan_id: Optional[str] = None
    plan_name: Optional[str] = None
    status: Optional[str] = None
