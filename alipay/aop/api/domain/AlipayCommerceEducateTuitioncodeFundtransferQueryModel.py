#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateTuitioncodeFundtransferQueryModel(AlipayModel):
    open_id: Optional[str] = None
    operation_type: Optional[str] = None
    out_order_no: Optional[str] = None
    out_req_no: Optional[str] = None
    smid: Optional[str] = None
    user_id: Optional[str] = None
