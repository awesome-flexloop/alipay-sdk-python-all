#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdRisktaskCreateModel(AlipayModel):
    out_biz_id: Optional[str] = None
    risk_info: Optional[str] = None
    risk_task_memo: Optional[str] = None
    task_source: Optional[str] = None
    task_type: Optional[str] = None
    tenant: Optional[str] = None
