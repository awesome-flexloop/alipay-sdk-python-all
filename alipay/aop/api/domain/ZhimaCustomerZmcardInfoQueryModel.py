#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerZmcardInfoQueryModel(AlipayModel):
    features: Optional[str] = None
    guest_cert_no: Optional[str] = None
    host_cert_no: Optional[str] = None
    host_cert_type: Optional[str] = None
    source: Optional[str] = None
