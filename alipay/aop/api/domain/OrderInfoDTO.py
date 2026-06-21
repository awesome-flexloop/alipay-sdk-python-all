#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderInfoDTO(AlipayModel):
    apply_id: Optional[str] = None
    create_time: Optional[str] = None
    operator_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    pid: Optional[str] = None
    request_id: Optional[str] = None
    result_code: Optional[str] = None
    result_desc: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
    sub_status: Optional[str] = None
