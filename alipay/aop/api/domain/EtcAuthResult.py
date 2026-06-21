#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EtcAuthResult(AlipayModel):
    auth_agreement_no: Optional[str] = None
    auth_time: Optional[str] = None
    card_no: Optional[str] = None
    issue_name: Optional[str] = None
    out_agreement_no: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    service_status: Optional[str] = None
    unauth_time: Optional[str] = None
