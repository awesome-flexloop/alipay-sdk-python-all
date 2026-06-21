#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitRewardInfo import BenefitRewardInfo
from alipay.aop.api.domain.BenefitTemplateDisplayInfo import BenefitTemplateDisplayInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitPlayLuckDrawTemplateInfo(AlipayModel):
    code: Optional[str] = None
    display_info: Optional[BenefitTemplateDisplayInfo] = None
    end_time: Optional[str] = None
    priority: Optional[str] = None
    reward_info: Optional[BenefitRewardInfo] = None
    scene_code: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    sub_scene_code: Optional[str] = None
