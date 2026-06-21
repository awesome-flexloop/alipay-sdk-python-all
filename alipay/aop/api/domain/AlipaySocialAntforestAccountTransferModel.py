#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialAntforestAccountTransferModel(AlipayModel):
    energy_account_from: Optional[str] = None
    energy_account_to: Optional[str] = None
    energy_count: Optional[str] = None
    ext_info: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    transfer_type: Optional[str] = None
    user_id: Optional[str] = None
