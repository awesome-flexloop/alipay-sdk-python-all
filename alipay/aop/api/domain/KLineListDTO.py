#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KLineDTO import KLineDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KLineListDTO(AlipayModel):
    items: Optional[KLineDTO] = None
