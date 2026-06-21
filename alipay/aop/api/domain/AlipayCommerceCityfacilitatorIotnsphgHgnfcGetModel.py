#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCityfacilitatorIotnsphgHgnfcGetModel(AlipayModel):
    biz_info: Optional[str] = None
    biz_tid: Optional[str] = None
    ext_info: Optional[str] = None
    push_product_name: Optional[str] = None
    req_id: Optional[str] = None
    service_id: Optional[str] = None
    sn: Optional[str] = None
    upper_biz_tid: Optional[str] = None
    upper_sn: Optional[str] = None
