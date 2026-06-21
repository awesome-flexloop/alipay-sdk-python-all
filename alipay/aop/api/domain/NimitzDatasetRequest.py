#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KVObj import KVObj
from alipay.aop.api.domain.NimitzPageCond import NimitzPageCond
from alipay.aop.api.domain.NimitzRangeCond import NimitzRangeCond
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NimitzDatasetRequest(AlipayModel):
    fields: Optional[str] = None
    individual_dim_keys: Optional[List[KVObj]] = None
    obj_dim_keys: Optional[str] = None
    page_cond: Optional[NimitzPageCond] = None
    range_cond: Optional[NimitzRangeCond] = None
    reversed: Optional[str] = None
    rs_dataset: Optional[str] = None
