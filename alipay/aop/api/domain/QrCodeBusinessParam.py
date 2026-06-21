#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QrCodeBusinessParam(AlipayModel):
    merchant_pid: Optional[str] = None
    merchant_smid: Optional[str] = None
    merhcant_name: Optional[str] = None
    shop_address: Optional[str] = None
    shop_id: Optional[str] = None
    store_id: Optional[str] = None
    store_name: Optional[str] = None
