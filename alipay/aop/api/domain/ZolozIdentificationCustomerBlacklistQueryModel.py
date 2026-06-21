#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZolozIdentificationCustomerBlacklistQueryModel(AlipayModel):
    apdid: Optional[str] = None
    apdid_token: Optional[str] = None
    biz_id: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    umid: Optional[str] = None
