#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRopgnRisktaskCreateModel(AlipayModel):
    extend_info: Optional[str] = None
    out_biz_id: Optional[str] = None
    task_source: Optional[str] = None
    task_type: Optional[str] = None
    tenant: Optional[str] = None
