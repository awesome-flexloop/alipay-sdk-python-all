#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanCollateralValuationSyncModel(AlipayModel):
    apply_no: Optional[str] = None
    eval_time: Optional[str] = None
    ext_info: Optional[str] = None
    out_request_no: Optional[str] = None
    rejected_code: Optional[str] = None
    rejected_reason: Optional[str] = None
    request_id: Optional[str] = None
    value: Optional[str] = None
