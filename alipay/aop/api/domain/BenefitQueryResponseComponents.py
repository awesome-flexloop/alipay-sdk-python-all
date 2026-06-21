#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitQueryResponseComponent import BenefitQueryResponseComponent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitQueryResponseComponents(AlipayModel):
    luck_draw_query_component: Optional[BenefitQueryResponseComponent] = None
