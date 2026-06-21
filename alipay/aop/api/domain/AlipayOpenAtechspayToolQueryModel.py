#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAtechspayToolQueryModel(AlipayModel):
    end_time: Optional[str] = None
    env: Optional[str] = None
    keyword: Optional[str] = None
    start_time: Optional[str] = None
    tool: Optional[str] = None
