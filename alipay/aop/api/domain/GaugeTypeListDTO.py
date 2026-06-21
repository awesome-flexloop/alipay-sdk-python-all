#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GaugeTypeInfoDTO import GaugeTypeInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GaugeTypeListDTO(AlipayModel):
    icon_url: Optional[str] = None
    records: Optional[List[GaugeTypeInfoDTO]] = None
    type: Optional[str] = None
