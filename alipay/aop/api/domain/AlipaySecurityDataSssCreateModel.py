#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JinyoutestopenidThree import JinyoutestopenidThree
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityDataSssCreateModel(AlipayModel):
    a: Optional[str] = None
    area_code: Optional[str] = None
    b: Optional[str] = None
    b_open_id: Optional[str] = None
    f: Optional[JinyoutestopenidThree] = None
