#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenDanielTestQueryModel(AlipayModel):
    body_str: Optional[str] = None
    strig_dtest: Optional[str] = None
