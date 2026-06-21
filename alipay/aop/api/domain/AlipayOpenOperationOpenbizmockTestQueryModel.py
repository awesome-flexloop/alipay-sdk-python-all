#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TestDemoWzw import TestDemoWzw
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationOpenbizmockTestQueryModel(AlipayModel):
    fuza: Optional[TestDemoWzw] = None
    out_open_id: Optional[str] = None
    u_test: Optional[str] = None
