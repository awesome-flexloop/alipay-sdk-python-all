#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryOrderProcessVO(AlipayModel):
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    operate_info: Optional[str] = None
    operate_time: Optional[str] = None
    operator_code: Optional[str] = None
    operator_name: Optional[str] = None
    order_code: Optional[str] = None
    order_id: Optional[str] = None
    order_type: Optional[str] = None
    process_status: Optional[str] = None
    remark: Optional[str] = None
