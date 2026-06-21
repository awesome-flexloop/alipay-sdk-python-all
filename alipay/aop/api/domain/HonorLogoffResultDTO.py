#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorLogoffResultDTO(AlipayModel):
    apply_no: Optional[str] = None
    channel_customer_id: Optional[str] = None
    logoff_err_desc: Optional[str] = None
    logoff_status: Optional[str] = None
    out_order_no: Optional[str] = None
