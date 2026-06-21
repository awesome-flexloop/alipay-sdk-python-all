#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpDishonestDefendantInfo import EpDishonestDefendantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpDishonestDefendantDataInfo(AlipayModel):
    hits: Optional[List[EpDishonestDefendantInfo]] = None
    total: Optional[str] = None
