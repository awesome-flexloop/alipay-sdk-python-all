#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FqQrCodeExtendParams import FqQrCodeExtendParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiIsvOpeninfoCreateModel(AlipayModel):
    ext_info: Optional[FqQrCodeExtendParams] = None
    isv_marketing_copy: Optional[str] = None
    merchant_name: Optional[str] = None
    out_request_no: Optional[str] = None
    smid: Optional[str] = None
    store_id: Optional[str] = None
