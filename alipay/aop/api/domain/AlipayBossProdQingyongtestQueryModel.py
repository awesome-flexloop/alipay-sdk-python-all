#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdQingyongtestQueryModel(AlipayModel):
    enum_2: Optional[str] = None
    enums: Optional[str] = None
    key_id: Optional[str] = None
