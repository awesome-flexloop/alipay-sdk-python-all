#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PublicComplex import PublicComplex
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityOpenbizmockTestQueryModel(AlipayModel):
    complex: Optional[List[PublicComplex]] = None
    longitude: Optional[str] = None
    mobile_number: Optional[str] = None
    test_boolean: Optional[str] = None
    test_date: Optional[str] = None
    test_number: Optional[str] = None
    test_price: Optional[str] = None
    test_string: Optional[str] = None
    test_string_not_list: Optional[str] = None
