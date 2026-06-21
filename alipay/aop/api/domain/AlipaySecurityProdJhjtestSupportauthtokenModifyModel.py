#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PublicTestProd import PublicTestProd
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdJhjtestSupportauthtokenModifyModel(AlipayModel):
    aaa: Optional[str] = None
    com_a: Optional[PublicTestProd] = None
    is_aasda: Optional[str] = None
