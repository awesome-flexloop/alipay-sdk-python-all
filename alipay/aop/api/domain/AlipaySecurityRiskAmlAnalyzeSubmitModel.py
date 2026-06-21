#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskAmlAnalyzeSubmitModel(AlipayModel):
    biz_code: Optional[str] = None
    extend_data: Optional[str] = None
    gmt_occur: Optional[str] = None
    request_id: Optional[str] = None
    tenant_id: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    trace_id: Optional[str] = None
