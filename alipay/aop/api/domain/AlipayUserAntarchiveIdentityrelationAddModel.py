#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AntArchiveIdentityCertificate import AntArchiveIdentityCertificate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAntarchiveIdentityrelationAddModel(AlipayModel):
    ext_info: Optional[str] = None
    rel_biz_type: Optional[str] = None
    rel_type: Optional[str] = None
    source_identity_certificate: Optional[AntArchiveIdentityCertificate] = None
    target_identity_certificate: Optional[AntArchiveIdentityCertificate] = None
