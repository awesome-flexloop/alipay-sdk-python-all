#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHzreferralformPageinfoGetModel(AlipayModel):
    doctor_cert_no: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    source: Optional[str] = None
    status_list: Optional[str] = None
