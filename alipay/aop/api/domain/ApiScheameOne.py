#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApiScheameTwo import ApiScheameTwo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApiScheameOne(AlipayModel):
    test_a: Optional[str] = None
    test_b: Optional[List[ApiScheameTwo]] = None
