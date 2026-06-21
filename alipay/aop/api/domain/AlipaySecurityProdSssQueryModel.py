#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.JinyouTestFive import JinyouTestFive
from alipay.aop.api.domain.PromiseDetail import PromiseDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdSssQueryModel(AlipayModel):
    aaa: Optional[str] = None
    aaa_open_id: Optional[str] = None
    bbb: Optional[str] = None
    tesst: Optional[List[PromiseDetail]] = None
    xxx: Optional[JinyouTestFive] = None
