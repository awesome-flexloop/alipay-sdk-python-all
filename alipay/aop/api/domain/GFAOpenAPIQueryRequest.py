#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GFAOpenAPIQueryRequest(AlipayModel):
    acceptance_id: Optional[str] = None
    biz_ev_code: Optional[str] = None
    out_business_no: Optional[str] = None
    service_type: Optional[str] = None
    sub_out_business_no: Optional[str] = None
    use_biz_ev_code: Optional[str] = None
    use_sub_out_business_no: Optional[str] = None
