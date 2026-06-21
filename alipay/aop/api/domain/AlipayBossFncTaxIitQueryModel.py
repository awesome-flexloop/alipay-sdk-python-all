#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IitBizDetailBillQueryPageOpenApiDTO import IitBizDetailBillQueryPageOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncTaxIitQueryModel(AlipayModel):
    iit_request: Optional[IitBizDetailBillQueryPageOpenApiDTO] = None
