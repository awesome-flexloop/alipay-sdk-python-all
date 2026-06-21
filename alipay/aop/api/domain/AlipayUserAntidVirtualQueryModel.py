#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAntidVirtualQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    identification_factor_content: Optional[str] = None
    identification_factor_type: Optional[str] = None
