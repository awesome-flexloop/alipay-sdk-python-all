#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JinyoutestopenidTwo import JinyoutestopenidTwo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JinyoutestopenidThree(AlipayModel):
    a: Optional[str] = None
    b: Optional[str] = None
    b_open_id: Optional[str] = None
    f: Optional[JinyoutestopenidTwo] = None
