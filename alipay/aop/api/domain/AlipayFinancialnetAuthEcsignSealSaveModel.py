#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthEcsignSealSaveModel(AlipayModel):
    enterprise_cert_no: Optional[str] = None
    enterprise_name: Optional[str] = None
    seal_description: Optional[str] = None
    seal_id: Optional[str] = None
    seal_name: Optional[str] = None
    seal_type: Optional[str] = None
