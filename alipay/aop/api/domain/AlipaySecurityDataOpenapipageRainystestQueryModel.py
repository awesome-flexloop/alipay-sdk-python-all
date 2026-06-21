#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityDataOpenapipageRainystestQueryModel(AlipayModel):
    input_param_01: Optional[str] = None
