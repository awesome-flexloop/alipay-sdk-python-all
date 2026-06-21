#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TestDemo import TestDemo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIsponetestWzwtestWzwtestQueryModel(AlipayModel):
    a_open_id: Optional[str] = None
    aaaa: Optional[str] = None
    bbbb: Optional[str] = None
    ccc: Optional[str] = None
    complex_a: Optional[TestDemo] = None
    complex_b: Optional[str] = None
    string_a: Optional[str] = None
    string_b: Optional[str] = None
    uid_a: Optional[str] = None
