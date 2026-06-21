#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CedsipeihuanCcomplex import CedsipeihuanCcomplex
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdOpenapiVBatchqueryModel(AlipayModel):
    d_amount: Optional[str] = None
    dd: Optional[str] = None
    ddf: Optional[str] = None
    jf: Optional[str] = None
    lk: Optional[str] = None
    longitudedd: Optional[str] = None
    longitudeeee: Optional[CedsipeihuanCcomplex] = None
    rr: Optional[str] = None
    x_njd: Optional[str] = None
