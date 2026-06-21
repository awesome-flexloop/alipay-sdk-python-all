#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsDataAutoFraudSyncModel(AlipayModel):
    avoid_loss_amount: Optional[str] = None
    avoid_loss_type: Optional[str] = None
    case_end_amount: Optional[str] = None
    fraud_query_request_no: Optional[str] = None
    fraud_result: Optional[str] = None
    report_no: Optional[str] = None
    request_no: Optional[str] = None
    syn_type: Optional[str] = None
