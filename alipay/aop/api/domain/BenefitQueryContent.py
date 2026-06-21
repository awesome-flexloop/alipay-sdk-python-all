#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BenefitLuckDrawTemplate import BenefitLuckDrawTemplate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitQueryContent(AlipayModel):
    luck_draw_templates: Optional[List[BenefitLuckDrawTemplate]] = None
