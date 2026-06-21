#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TrendQueryRequest import TrendQueryRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantQipanTrendQueryModel(AlipayModel):
    index_key: Optional[str] = None
    request_params: Optional[TrendQueryRequest] = None
