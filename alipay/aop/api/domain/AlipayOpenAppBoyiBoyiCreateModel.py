#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GavinTestnew import GavinTestnew
from alipay.aop.api.domain.GavintestNewLeveaOne import GavintestNewLeveaOne
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppBoyiBoyiCreateModel(AlipayModel):
    com: Optional[GavintestNewLeveaOne] = None
    des: Optional[str] = None
    desd: Optional[GavinTestnew] = None
    desdmm: Optional[str] = None
    header: Optional[str] = None
    med: Optional[str] = None
    query: Optional[str] = None
