#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetOutPutRequest(AlipayModel):
    cert_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_voucher_id: Optional[str] = None
    project_id: Optional[str] = None
    tele_no: Optional[str] = None
