#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TestDemo import TestDemo
from alipay.aop.api.domain.TestDemoWzw import TestDemoWzw
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationOpenbizmockPatchQueryModel(AlipayModel):
    b_query: Optional[str] = None
    c_body: Optional[str] = None
    complex_a: Optional[TestDemo] = None
    complex_b: Optional[TestDemo] = None
    complex_c: Optional[TestDemoWzw] = None
    complex_d: Optional[TestDemoWzw] = None
    id_type_modify_open_id: Optional[str] = None
    id_typea: Optional[str] = None
    price: Optional[str] = None
    uida: Optional[str] = None
