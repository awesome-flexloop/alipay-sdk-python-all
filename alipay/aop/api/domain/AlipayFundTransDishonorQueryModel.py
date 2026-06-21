#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransDishonorQueryModel(AlipayModel):
    dishonor_begin: Optional[str] = None
    dishonor_end: Optional[str] = None
    page: Optional[str] = None
