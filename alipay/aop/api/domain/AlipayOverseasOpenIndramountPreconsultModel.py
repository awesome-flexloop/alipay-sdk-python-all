#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IndrMoneyDTO import IndrMoneyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasOpenIndramountPreconsultModel(AlipayModel):
    original_amount: Optional[IndrMoneyDTO] = None
    scene_type: Optional[str] = None
