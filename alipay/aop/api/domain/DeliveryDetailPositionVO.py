#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeliveryDetailPositionContentVO import DeliveryDetailPositionContentVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryDetailPositionVO(AlipayModel):
    position_code: Optional[str] = None
    position_content: Optional[DeliveryDetailPositionContentVO] = None
