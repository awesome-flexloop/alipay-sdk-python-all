#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NimitzDimRequest import NimitzDimRequest
from alipay.aop.api.domain.NimitzQueryContext import NimitzQueryContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneQuotationNimitzDimQueryModel(AlipayModel):
    context: Optional[NimitzQueryContext] = None
    ext: Optional[str] = None
    nimitz_dim_request: Optional[NimitzDimRequest] = None
    opt: Optional[str] = None
    request_id: Optional[str] = None
