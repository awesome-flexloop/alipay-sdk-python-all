#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppDanielQueryModel(AlipayModel):
    daniel_path: Optional[str] = None
    daniel_query: Optional[str] = None
