#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PublicComplexWzw import PublicComplexWzw
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PublicComplex(AlipayModel):
    complex_testa: Optional[PublicComplexWzw] = None
    test_boolean: Optional[str] = None
    test_date: Optional[str] = None
    test_new: Optional[str] = None
    test_number: Optional[str] = None
    test_price: Optional[str] = None
    test_string: Optional[str] = None
    test_string_open_id: Optional[str] = None
    update_test: Optional[str] = None
