#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GavintestNewLeveaOne import GavintestNewLeveaOne
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdDfesfDefBatchqueryModel(AlipayModel):
    dd: Optional[GavintestNewLeveaOne] = None
    latitude: Optional[str] = None
