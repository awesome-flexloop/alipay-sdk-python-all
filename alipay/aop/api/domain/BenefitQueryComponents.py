#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitQueryComponent import BenefitQueryComponent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitQueryComponents(AlipayModel):
    luck_draw_query_component: Optional[BenefitQueryComponent] = None
