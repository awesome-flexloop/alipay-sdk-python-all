#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdDateTestSendModel(AlipayModel):
    a_open_id: Optional[str] = None
    b_open_id: Optional[str] = None
    test_a: Optional[str] = None
    test_b: Optional[str] = None
