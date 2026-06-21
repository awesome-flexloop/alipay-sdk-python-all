#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.StandardVoucherMultipleConditionQueryRequest import StandardVoucherMultipleConditionQueryRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGffundStandardvoucherBatchqueryModel(AlipayModel):
    standard_voucher_multiple_condition_query_request: Optional[StandardVoucherMultipleConditionQueryRequest] = None
