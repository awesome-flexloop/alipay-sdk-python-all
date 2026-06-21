#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JhjTestNew import JhjTestNew
from alipay.aop.api.domain.JhjtestDoc import JhjtestDoc
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdJhjtestPredocCancelModel(AlipayModel):
    com_a: Optional[JhjtestDoc] = None
    com_c: Optional[JhjTestNew] = None
    is_s: Optional[str] = None
    isasdasd: Optional[str] = None
    price_a_input: Optional[str] = None
    sdd: Optional[str] = None
    test_a: Optional[str] = None
    test_a_openid: Optional[str] = None
