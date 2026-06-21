#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpCrlevelQueryModel(AlipayModel):
    auth_no: Optional[str] = None
    auth_url: Optional[str] = None
    cognizant_cert_no: Optional[str] = None
    cognizant_name: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
