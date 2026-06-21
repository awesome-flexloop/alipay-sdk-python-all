#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SenderInfoVO import SenderInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InboundOrder(AlipayModel):
    ext_info: Optional[str] = None
    inbound_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    remark: Optional[str] = None
    sender_info_vo: Optional[SenderInfoVO] = None
    warehouse_code: Optional[str] = None
