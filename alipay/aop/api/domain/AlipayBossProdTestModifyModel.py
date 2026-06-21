#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PublicComplex import PublicComplex
from alipay.aop.api.domain.PublicComplexWzw import PublicComplexWzw
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdTestModifyModel(AlipayModel):
    complex_copy: Optional[PublicComplex] = None
    complex_copy_2: Optional[PublicComplexWzw] = None
    complex_ref: Optional[PublicComplex] = None
    lisit_test: Optional[List[PublicComplex]] = None
    list_complex_copy: Optional[List[PublicComplex]] = None
    test_a: Optional[str] = None
    test_aaa: Optional[str] = None
    test_boolean: Optional[str] = None
    test_date: Optional[str] = None
    test_number: Optional[str] = None
    test_number_2: Optional[str] = None
    test_price: Optional[str] = None
    test_string: Optional[str] = None
    test_string_open_ids: Optional[str] = None
