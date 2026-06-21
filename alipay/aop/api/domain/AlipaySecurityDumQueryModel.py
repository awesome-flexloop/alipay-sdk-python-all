#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JinyoutestopenidThree import JinyoutestopenidThree
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityDumQueryModel(AlipayModel):
    cc_open_id: Optional[str] = None
    ccc: Optional[str] = None
    f: Optional[JinyoutestopenidThree] = None
    zip: Optional[str] = None
