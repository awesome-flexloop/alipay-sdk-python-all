#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreativityFatigue import CreativityFatigue
from alipay.aop.api.domain.DeliveryFatigueContent import DeliveryFatigueContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryPositionContentVO(AlipayModel):
    content_fatigue: Optional[DeliveryFatigueContent] = None
    content_info_log: Optional[str] = None
    creativity_fatigue: Optional[CreativityFatigue] = None
    image_url: Optional[str] = None
    jump_url: Optional[str] = None
    scm: Optional[str] = None
