#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryTaxPaymentrouteQueryModel(AlipayModel):
    bt: Optional[str] = None
    ck: Optional[str] = None
    open_id: Optional[str] = None
    source: Optional[str] = None
    txn_amt: Optional[str] = None
    user_id: Optional[str] = None
    v: Optional[str] = None
