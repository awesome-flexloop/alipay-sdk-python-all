#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MetroOdItem import MetroOdItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MetroOdDetailResult(AlipayModel):
    code: Optional[str] = None
    data: Optional[List[MetroOdItem]] = None
    message: Optional[str] = None
