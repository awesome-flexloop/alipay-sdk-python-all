#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitActionComponent import BenefitActionComponent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitActionComponents(AlipayModel):
    luck_draw_action_component: Optional[BenefitActionComponent] = None
