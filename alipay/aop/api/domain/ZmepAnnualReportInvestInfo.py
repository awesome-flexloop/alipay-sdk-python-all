#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmepAnnualReportInvestInfo(AlipayModel):
    ep_cert_no: Optional[str] = None
    invest_ep_name: Optional[str] = None
