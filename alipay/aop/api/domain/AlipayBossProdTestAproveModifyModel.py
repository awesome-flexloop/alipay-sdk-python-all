#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PublicComplex import PublicComplex
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdTestAproveModifyModel(AlipayModel):
    complex_copy: Optional[PublicComplex] = None
    complex_ref: Optional[PublicComplex] = None
    test_a: Optional[str] = None
    test_string: Optional[str] = None
    test_string_open_id: Optional[str] = None
