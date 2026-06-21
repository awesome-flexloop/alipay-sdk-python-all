#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitOrderInfo import BenefitOrderInfo
from alipay.aop.api.domain.BenefitPlayLuckDrawTemplateInfo import BenefitPlayLuckDrawTemplateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitLuckDrawTemplate(AlipayModel):
    have_participated: Optional[str] = None
    play_luck_draw_order_info: Optional[BenefitOrderInfo] = None
    play_luck_draw_template_info: Optional[BenefitPlayLuckDrawTemplateInfo] = None
