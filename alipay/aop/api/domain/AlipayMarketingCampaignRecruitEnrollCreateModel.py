#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecruitEnrollBaseInfo import RecruitEnrollBaseInfo
from alipay.aop.api.domain.RecruitEnrollContent import RecruitEnrollContent
from alipay.aop.api.domain.RecruitEnrollMaterial import RecruitEnrollMaterial
from alipay.aop.api.domain.RecruitServingTarget import RecruitServingTarget
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignRecruitEnrollCreateModel(AlipayModel):
    enroll_base_info: Optional[RecruitEnrollBaseInfo] = None
    enroll_content: Optional[RecruitEnrollContent] = None
    enroll_material: Optional[RecruitEnrollMaterial] = None
    out_biz_no: Optional[str] = None
    serving_target: Optional[RecruitServingTarget] = None
