#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GaugeTypeInfoDTO(AlipayModel):
    id: Optional[str] = None
    name: Optional[str] = None
    ques_count: Optional[str] = None
    sub_type: Optional[str] = None
    type: Optional[str] = None
