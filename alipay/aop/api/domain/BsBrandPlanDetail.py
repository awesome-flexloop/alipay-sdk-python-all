#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BsBrandPlanIntro import BsBrandPlanIntro
from alipay.aop.api.domain.BsPlanBrandInfo import BsPlanBrandInfo
from alipay.aop.api.domain.BsPlanInviteConfig import BsPlanInviteConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BsBrandPlanDetail(AlipayModel):
    brand_info: Optional[BsPlanBrandInfo] = None
    intro: Optional[BsBrandPlanIntro] = None
    invite_config: Optional[BsPlanInviteConfig] = None
    plan_id: Optional[str] = None
    solution_code: Optional[str] = None
