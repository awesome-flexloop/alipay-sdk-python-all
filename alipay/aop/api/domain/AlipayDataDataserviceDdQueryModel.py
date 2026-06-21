#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceDdQueryModel(AlipayModel):
    amount: Optional[str] = None
    qwe: Optional[str] = None
    test_openid: Optional[str] = None
    total: Optional[str] = None
    weight: Optional[str] = None
