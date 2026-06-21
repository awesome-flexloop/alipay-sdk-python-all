#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OutOperator import OutOperator
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OutMktAccount(AlipayModel):
    mkt_owner_id: Optional[str] = None
    mkt_owner_name: Optional[str] = None
    out_operators: Optional[List[OutOperator]] = None
    payment_owner_id: Optional[str] = None
    payment_owner_name: Optional[str] = None
