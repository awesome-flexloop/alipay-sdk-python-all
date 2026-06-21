#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GFAOpenAPIAcceptanceResult(AlipayModel):
    acceptance_id: Optional[str] = None
    data: Optional[str] = None
    need_retry: Optional[str] = None
    out_business_no: Optional[str] = None
    result_code: Optional[str] = None
    result_message: Optional[str] = None
    service_type: Optional[str] = None
    solution_id: Optional[str] = None
    sub_out_business_no: Optional[str] = None
