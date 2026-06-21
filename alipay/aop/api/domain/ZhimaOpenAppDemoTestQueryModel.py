#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PublicComplex import PublicComplex
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaOpenAppDemoTestQueryModel(AlipayModel):
    copy_complex: Optional[List[PublicComplex]] = None
    platform_a: Optional[str] = None
    ref_complex: Optional[PublicComplex] = None
    test_1: Optional[str] = None
    test_date: Optional[str] = None
    test_number: Optional[str] = None
    test_other: Optional[str] = None
    test_price: Optional[str] = None
    test_string: Optional[str] = None
    test_string_open_id: Optional[str] = None
