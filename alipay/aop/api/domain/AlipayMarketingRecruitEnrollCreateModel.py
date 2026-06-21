#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecruitEnrollInfo import RecruitEnrollInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingRecruitEnrollCreateModel(AlipayModel):
    enroll_info: Optional[RecruitEnrollInfo] = None
    enroll_scene_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    plan_id: Optional[str] = None
