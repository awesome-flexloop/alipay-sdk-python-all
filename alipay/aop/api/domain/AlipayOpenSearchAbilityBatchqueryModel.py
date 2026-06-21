#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SearchOperPageQueryRequest import SearchOperPageQueryRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSearchAbilityBatchqueryModel(AlipayModel):
    biz_data: Optional[SearchOperPageQueryRequest] = None
    biz_type: Optional[str] = None
    opt_type: Optional[str] = None
