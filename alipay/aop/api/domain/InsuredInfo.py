#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsuredInfo(AlipayModel):
    ext_info: Optional[str] = None
    insured_birthday: Optional[str] = None
    insured_cert_no: Optional[str] = None
    insured_cert_type: Optional[str] = None
    insured_name: Optional[str] = None
    insured_status: Optional[str] = None
