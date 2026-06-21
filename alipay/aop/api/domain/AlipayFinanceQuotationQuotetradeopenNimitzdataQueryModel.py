#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DatasetRequest import DatasetRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinanceQuotationQuotetradeopenNimitzdataQueryModel(AlipayModel):
    dataset_request: Optional[DatasetRequest] = None
    request_id: Optional[str] = None
