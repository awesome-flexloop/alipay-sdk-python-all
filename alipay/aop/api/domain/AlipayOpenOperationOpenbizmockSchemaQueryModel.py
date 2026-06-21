#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TestDemo import TestDemo
from alipay.aop.api.domain.TestDemoWzw import TestDemoWzw
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationOpenbizmockSchemaQueryModel(AlipayModel):
    a: Optional[str] = None
    b: Optional[str] = None
    c: Optional[str] = None
    complex_a: Optional[TestDemo] = None
    fuza: Optional[TestDemoWzw] = None
    id_type: Optional[str] = None
    open_id: Optional[str] = None
    uid: Optional[str] = None
    uid_a: Optional[str] = None
