#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenidComplex import OpenidComplex
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppTestGrayCreateModel(AlipayModel):
    a: Optional[str] = None
    b: Optional[str] = None
    body: Optional[str] = None
    body_1: Optional[str] = None
    c: Optional[str] = None
    complex_param: Optional[OpenidComplex] = None
    oid: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
