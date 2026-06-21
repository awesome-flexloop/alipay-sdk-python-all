#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CorporateSealRectOpenVO import CorporateSealRectOpenVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PublicComplexWzw(AlipayModel):
    complex_a: Optional[CorporateSealRectOpenVO] = None
    test_boolean: Optional[str] = None
    test_number: Optional[str] = None
    test_string: Optional[str] = None
    test_string_open_id: Optional[str] = None
