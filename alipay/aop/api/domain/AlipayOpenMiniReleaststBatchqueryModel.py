#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GavintestNewLeveaOne import GavintestNewLeveaOne
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniReleaststBatchqueryModel(AlipayModel):
    canshu: Optional[str] = None
    fuza: Optional[GavintestNewLeveaOne] = None
