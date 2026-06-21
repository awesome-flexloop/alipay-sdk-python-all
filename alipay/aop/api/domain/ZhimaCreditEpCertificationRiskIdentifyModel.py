#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpCertificationRiskIdentifyModel(AlipayModel):
    biz_no: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    risk_identify_type: Optional[str] = None
    user_cert_no: Optional[str] = None
    user_name: Optional[str] = None
