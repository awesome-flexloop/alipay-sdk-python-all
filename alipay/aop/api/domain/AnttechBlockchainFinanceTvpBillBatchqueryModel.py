#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TrustAccountInfo import TrustAccountInfo
from alipay.aop.api.domain.TrustEntityInfo import TrustEntityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceTvpBillBatchqueryModel(AlipayModel):
    page_index: Optional[str] = None
    page_size: Optional[str] = None
    payee_account: Optional[TrustAccountInfo] = None
    payee_entity: Optional[TrustEntityInfo] = None
    payer_entity: Optional[TrustEntityInfo] = None
    product_code: Optional[str] = None
    query_date: Optional[str] = None
