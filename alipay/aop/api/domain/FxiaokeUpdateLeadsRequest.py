#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FxiaokeUpdateLeadsRequest(AlipayModel):
    bd_work_no: Optional[str] = None
    leads_code: Optional[str] = None
    leads_source_partner_id: Optional[str] = None
    modifier: Optional[str] = None
    source: Optional[str] = None
