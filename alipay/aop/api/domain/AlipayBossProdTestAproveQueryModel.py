#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Apitestjhj import Apitestjhj
from alipay.aop.api.domain.PublicComplex import PublicComplex
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdTestAproveQueryModel(AlipayModel):
    complex_a: Optional[PublicComplex] = None
    complex_b: Optional[PublicComplex] = None
    platform_a: Optional[str] = None
    platform_complex_a: Optional[Apitestjhj] = None
    test_open_id: Optional[str] = None
    test_uid: Optional[str] = None
