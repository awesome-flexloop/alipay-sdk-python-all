#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitActionResponseComponent import BenefitActionResponseComponent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitActionResponseComponents(AlipayModel):
    luck_draw_action_component: Optional[BenefitActionResponseComponent] = None
