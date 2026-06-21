#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogVoiceMediaaudioUploadModel(AlipayModel):
    data: Optional[str] = None
    extinfo_a: Optional[str] = None
    extinfo_b: Optional[str] = None
    extinfo_c: Optional[str] = None
    extinfo_d: Optional[str] = None
    labeltime: Optional[str] = None
    vname: Optional[str] = None
    vtype: Optional[str] = None
