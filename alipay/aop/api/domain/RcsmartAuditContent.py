#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RcsmartAuditContent(AlipayModel):
    content_biz_type: Optional[str] = None
    content_data: Optional[str] = None
    content_type: Optional[str] = None
    ext_param: Optional[str] = None
    file_id: Optional[str] = None
    out_content_id: Optional[str] = None
