#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitDisplayInfo(AlipayModel):
    benefit_description: Optional[str] = None
    benefit_icon_url: Optional[str] = None
    benefit_name: Optional[str] = None
    pass_through_info: Optional[str] = None
