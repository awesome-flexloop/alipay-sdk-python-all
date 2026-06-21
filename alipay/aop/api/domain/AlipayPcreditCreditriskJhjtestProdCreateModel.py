#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PublicTestProd import PublicTestProd
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditCreditriskJhjtestProdCreateModel(AlipayModel):
    a_openid: Optional[str] = None
    b_openid: Optional[str] = None
    complex: Optional[PublicTestProd] = None
    test_a: Optional[str] = None
    test_b: Optional[str] = None
