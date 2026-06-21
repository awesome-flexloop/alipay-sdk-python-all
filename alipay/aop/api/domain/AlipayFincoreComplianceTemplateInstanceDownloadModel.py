#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceTemplateInstanceDownloadModel(AlipayModel):
    duration: Optional[str] = None
    required_validate: Optional[str] = None
    type: Optional[str] = None
    voucher_id: Optional[str] = None
