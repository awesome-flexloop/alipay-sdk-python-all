#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecruitServingTargetCity import RecruitServingTargetCity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecruitServingTarget(AlipayModel):
    city: Optional[RecruitServingTargetCity] = None
