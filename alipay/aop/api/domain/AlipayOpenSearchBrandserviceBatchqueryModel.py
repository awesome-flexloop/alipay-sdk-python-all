#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ServiceQueryByConditionRequest import ServiceQueryByConditionRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSearchBrandserviceBatchqueryModel(AlipayModel):
    biz_data: Optional[ServiceQueryByConditionRequest] = None
    biz_type: Optional[str] = None
    opt_type: Optional[str] = None
