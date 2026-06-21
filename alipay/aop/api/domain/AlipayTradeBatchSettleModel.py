#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SettleClause import SettleClause
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeBatchSettleModel(AlipayModel):
    biz_product: Optional[str] = None
    extend_params: Optional[str] = None
    out_request_no: Optional[str] = None
    settle_clauses: Optional[List[SettleClause]] = None
    settle_type: Optional[str] = None
