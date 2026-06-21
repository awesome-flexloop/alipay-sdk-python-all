#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChannelPutPlanCrowdDTO(AlipayModel):
    ext_crowd_key: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
