#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KLineListDTO import KLineListDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ObjKLineDTO(AlipayModel):
    list: Optional[List[KLineListDTO]] = None
    period: Optional[str] = None
    split: Optional[str] = None
    symbol: Optional[str] = None
