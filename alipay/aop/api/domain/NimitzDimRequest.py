#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KVObj import KVObj
from alipay.aop.api.domain.NimitzPageCond import NimitzPageCond
from alipay.aop.api.domain.NimitzRangeCond import NimitzRangeCond
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NimitzDimRequest(AlipayModel):
    fields: Optional[str] = None
    kv_attributes: Optional[List[KVObj]] = None
    page_cond: Optional[NimitzPageCond] = None
    range_attributes: Optional[List[NimitzRangeCond]] = None
    rs_dataset: Optional[str] = None
