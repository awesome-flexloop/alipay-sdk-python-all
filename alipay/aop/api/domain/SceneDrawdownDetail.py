#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneDrawdownDetail(AlipayModel):
    drawdown_no: Optional[str] = None
    fin_drawdown_no: Optional[str] = None
