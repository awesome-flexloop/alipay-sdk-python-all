#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InboundOrderVO(AlipayModel):
    ext_info: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    inbound_order_id: Optional[str] = None
    inbound_type: Optional[str] = None
    notice_date: Optional[str] = None
    operator_id: Optional[str] = None
    operator_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    status: Optional[str] = None
    warehouse_code: Optional[str] = None
