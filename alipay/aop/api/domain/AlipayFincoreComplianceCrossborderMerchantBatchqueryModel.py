#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BaseCrossborderMerchantInfo import BaseCrossborderMerchantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceCrossborderMerchantBatchqueryModel(AlipayModel):
    biz_source: Optional[str] = None
    org_list: Optional[List[BaseCrossborderMerchantInfo]] = None
    out_biz_no: Optional[str] = None
    total: Optional[str] = None
