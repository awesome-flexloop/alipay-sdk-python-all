#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationTestOpenapiQueryModel(AlipayModel):
    id_type: Optional[str] = None
    open_id: Optional[str] = None
    price_a: Optional[str] = None
    test_b: Optional[str] = None
    test_c: Optional[str] = None
    u_test: Optional[str] = None
