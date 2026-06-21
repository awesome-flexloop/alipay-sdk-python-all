#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecruitMaterialInfo import RecruitMaterialInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecruitEnrollMaterial(AlipayModel):
    materials: Optional[List[RecruitMaterialInfo]] = None
