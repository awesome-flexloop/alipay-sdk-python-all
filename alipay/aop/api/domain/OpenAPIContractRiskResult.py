#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenAPIContractRiskResult(AlipayModel):
    content: Optional[str] = None
    deal_tip: Optional[str] = None
    is_block: Optional[str] = None
    result: Optional[str] = None
    result_code: Optional[str] = None
    result_msg: Optional[str] = None
    risk_level: Optional[str] = None
    risk_name: Optional[str] = None
    risk_type: Optional[str] = None
    summay: Optional[str] = None
    v_id: Optional[str] = None
