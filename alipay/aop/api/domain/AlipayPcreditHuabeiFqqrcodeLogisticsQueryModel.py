#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FqQrCodeExtendParams import FqQrCodeExtendParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiFqqrcodeLogisticsQueryModel(AlipayModel):
    fqqr_code_ext_info: Optional[FqQrCodeExtendParams] = None
    merchant_id: Optional[str] = None
    out_request_no: Optional[str] = None
    process_id: Optional[str] = None
    source: Optional[str] = None
