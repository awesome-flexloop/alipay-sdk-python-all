#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditContractBorrowInitializeModel(AlipayModel):
    callback_url: Optional[str] = None
    category: Optional[str] = None
    ext: Optional[str] = None
    isv_mode: Optional[str] = None
    mode: Optional[str] = None
    notify_addr: Optional[str] = None
    out_trans_no: Optional[str] = None
    qr_code: Optional[str] = None
    service_id: Optional[str] = None
