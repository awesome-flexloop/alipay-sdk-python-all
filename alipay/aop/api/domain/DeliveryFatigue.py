#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreativityFatigue import CreativityFatigue
from alipay.aop.api.domain.DeliveryFatigueContent import DeliveryFatigueContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryFatigue(AlipayModel):
    action: Optional[str] = None
    content_fatigue: Optional[DeliveryFatigueContent] = None
    creativity_fatigue: Optional[CreativityFatigue] = None
    position_code: Optional[str] = None
    scm: Optional[str] = None
