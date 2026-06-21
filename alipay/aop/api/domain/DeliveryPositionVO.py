#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryPositionContentVO import DeliveryPositionContentVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryPositionVO(AlipayModel):
    position_code: Optional[str] = None
    position_content: Optional[List[DeliveryPositionContentVO]] = None
