#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OutboundOrderVO(AlipayModel):
    cancel_reason: Optional[str] = None
    ext_info: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    notice_date: Optional[str] = None
    operator_id: Optional[str] = None
    operator_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    outbound_order_id: Optional[str] = None
    outbound_type: Optional[str] = None
    remark: Optional[str] = None
    status: Optional[str] = None
    warehouse_code: Optional[str] = None
