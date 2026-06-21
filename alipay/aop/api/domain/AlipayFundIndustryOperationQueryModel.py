#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundIndustryOperationQueryModel(AlipayModel):
    operation_id: Optional[str] = None
    pay_out_request_no: Optional[str] = None
    refund_out_request_no: Optional[str] = None
