#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NimitzDatasetRequest import NimitzDatasetRequest
from alipay.aop.api.domain.NimitzQueryContext import NimitzQueryContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneQuotationNimitzDatasetQueryModel(AlipayModel):
    context: Optional[NimitzQueryContext] = None
    ext: Optional[str] = None
    nimitz_dataset_request: Optional[NimitzDatasetRequest] = None
    opt: Optional[str] = None
    request_id: Optional[str] = None
