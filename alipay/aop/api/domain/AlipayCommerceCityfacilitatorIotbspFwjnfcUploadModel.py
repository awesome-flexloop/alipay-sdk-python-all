#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCityfacilitatorIotbspFwjnfcUploadModel(AlipayModel):
    fetch_time: Optional[str] = None
    nfc_sn: Optional[str] = None
    open_id: Optional[str] = None
    pid: Optional[str] = None
    upper_sn: Optional[str] = None
    url: Optional[str] = None
