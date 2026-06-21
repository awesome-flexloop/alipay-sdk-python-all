#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmepTaxViolationInfo(AlipayModel):
    ajxz: Optional[str] = None
    event_time: Optional[str] = None
    nsr_cert_no: Optional[str] = None
    nsr_name: Optional[str] = None
    pub_time: Optional[str] = None
    registered_address: Optional[str] = None
    xgflyjjswclcfqk: Optional[str] = None
    zywfss: Optional[str] = None
    zzjg_code: Optional[str] = None
