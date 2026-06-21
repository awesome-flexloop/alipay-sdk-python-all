#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankEcnyEntwalletCreateQueryModel(AlipayModel):
    ent_cert_no: Optional[str] = None
    ent_cert_type: Optional[str] = None
    ent_name: Optional[str] = None
    out_request_no: Optional[str] = None
    process_no: Optional[str] = None
