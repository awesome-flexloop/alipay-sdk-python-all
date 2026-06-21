#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FqQrCodeExtendParams import FqQrCodeExtendParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiFqqrcodeHbfqBindModel(AlipayModel):
    bind_type: Optional[str] = None
    code_type: Optional[str] = None
    fqqr_code_ext_info: Optional[FqQrCodeExtendParams] = None
    merchant_id: Optional[str] = None
    out_request_no: Optional[str] = None
    qr_code_token: Optional[str] = None
    smid: Optional[str] = None
    source: Optional[str] = None
    store_id: Optional[str] = None
