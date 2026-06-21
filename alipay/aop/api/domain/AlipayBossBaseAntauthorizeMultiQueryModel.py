#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiDimAuthAmountQuery import MultiDimAuthAmountQuery
from alipay.aop.api.domain.QueryInfo import QueryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossBaseAntauthorizeMultiQueryModel(AlipayModel):
    query: Optional[MultiDimAuthAmountQuery] = None
    query_info: Optional[QueryInfo] = None
