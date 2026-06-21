#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderNpassporterBenefitCreateModel(AlipayModel):
    benefits_list: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    phone: Optional[str] = None
    project_id: Optional[str] = None
    solution_type: Optional[str] = None
