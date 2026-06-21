#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataTwentyTwoQueryModel(AlipayModel):
    body: Optional[str] = None
    body_a: Optional[str] = None
    id: Optional[str] = None
    id_open_id: Optional[str] = None
    path: Optional[str] = None
    query: Optional[str] = None
