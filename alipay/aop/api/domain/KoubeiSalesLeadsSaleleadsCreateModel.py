#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiSalesLeadsSaleleadsCreateModel(AlipayModel):
    biz_id: Optional[str] = None
    biz_principle_type: Optional[str] = None
    leads_tags: Optional[str] = None
    leads_type: Optional[str] = None
    memo: Optional[str] = None
    request_id: Optional[str] = None
