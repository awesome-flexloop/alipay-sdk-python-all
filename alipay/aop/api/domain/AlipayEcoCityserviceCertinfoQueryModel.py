#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CertInfoRequest import CertInfoRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCityserviceCertinfoQueryModel(AlipayModel):
    cert_infos: Optional[List[CertInfoRequest]] = None
