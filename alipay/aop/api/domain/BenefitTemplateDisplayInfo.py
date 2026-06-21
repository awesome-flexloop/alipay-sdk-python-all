#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitTemplateDisplayInfo(AlipayModel):
    activity_desc: Optional[str] = None
    activity_name: Optional[str] = None
    activity_rule_desc: Optional[str] = None
