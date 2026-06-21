#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationOpenbizmockTesttestnumberQueryModel(AlipayModel):
    a: Optional[str] = None
    b: Optional[str] = None
    c: Optional[str] = None
    keykey: Optional[str] = None
    test_1: Optional[str] = None
    test_2: Optional[str] = None
