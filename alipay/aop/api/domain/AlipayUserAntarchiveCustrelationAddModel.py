#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AntArchiveIdentityCertificate import AntArchiveIdentityCertificate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAntarchiveCustrelationAddModel(AlipayModel):
    cust_id: Optional[str] = None
    identity_certificate: Optional[AntArchiveIdentityCertificate] = None
